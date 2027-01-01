#!/usr/bin/env python3
"""API-backed collection runner for Alibaba.com Keyword Intelligence."""
from __future__ import annotations
import argparse, csv, datetime as dt, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

USER_AGENT = "Justin-Alibaba-Keyword-Intelligence/1.0"

def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def safe_error(exc):
    if isinstance(exc, urllib.error.HTTPError): return f"http_{exc.code}"
    if isinstance(exc, TimeoutError): return "timeout"
    if isinstance(exc, urllib.error.URLError): return "network_error"
    return type(exc).__name__

def request_bytes(url, method="GET", headers=None, body=None, timeout=30):
    attempts = 3 if method.upper() in {"GET", "HEAD"} else 1
    for attempt in range(attempts):
        req = urllib.request.Request(url, data=body, headers={"User-Agent":USER_AGENT, **(headers or {})}, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as exc:
            if attempt + 1 >= attempts or exc.code not in {429, 500, 502, 503, 504}:
                raise
            time.sleep(min(2 ** attempt, 8))
        except urllib.error.URLError:
            if attempt + 1 >= attempts:
                raise
            time.sleep(min(2 ** attempt, 8))
    raise RuntimeError("request retries exhausted")

def request_json(url, method="GET", headers=None, payload=None, timeout=30):
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    h = {"Accept":"application/json"}
    if payload is not None: h["Content-Type"]="application/json"
    h.update(headers or {})
    return json.loads(request_bytes(url,method,h,body,timeout))

def parse_google_suggest(payload):
    if not isinstance(payload,list) or len(payload)<2 or not isinstance(payload[1],list): return []
    return [str(x).strip() for x in payload[1] if str(x).strip()]

def unique(values):
    seen,result=set(),[]
    for value in values:
        clean=re.sub(r"\s+"," ",value).strip(); key=clean.casefold()
        if clean and key not in seen: seen.add(key); result.append(clean)
    return result

def google_autocomplete(seeds,hl,gl,limit):
    """Recursively expand suggestions; limit is the total query budget."""
    rows,warnings,status=[],[],"completed"
    queried=set()
    queue=unique(seeds)
    round_stats=[]
    stagnant_rounds=0
    max_rounds=4
    for round_no in range(1,max_rounds+1):
        batch=[q for q in queue if q.casefold() not in queried][:max(0,limit-len(queried))]
        if not batch: break
        queue=[]
        round_new=[]
        for seed in batch:
            queried.add(seed.casefold())
            time.sleep(0.35)
            url="https://suggestqueries.google.com/complete/search?"+urllib.parse.urlencode({"client":"firefox","hl":hl,"gl":gl,"q":seed})
            try:
                suggestions=parse_google_suggest(request_json(url,timeout=20))
                for rank,term in enumerate(suggestions,1):
                    rows.append({"keyword":term,"source_type":"observed_autocomplete","channel":"google_autocomplete",
                        "query_seed":seed,"locale":f"{hl}-{gl}","rank":rank,"round":round_no,
                        "source_url":url,"retrieved_at":utc_now()})
                    if term.casefold() not in queried:
                        round_new.append(term)
            except Exception as exc:
                status="partial" if rows else "failed"
                warnings.append("google_autocomplete:"+safe_error(exc))
        next_queue=unique(round_new)
        round_stats.append({"round":round_no,"queries":len(batch),"new_suggestions":len(next_queue)})
        previous=max(1,len(batch))
        if len(next_queue)<previous*0.05: stagnant_rounds+=1
        else: stagnant_rounds=0
        queue=next_queue
        if stagnant_rounds>=2: break
    return rows,status,warnings,{"queries_executed":len(queried),"rounds":round_stats}

def google_cse(seeds,limit):
    key,cx=os.getenv("GOOGLE_API_KEY","").strip(),os.getenv("GOOGLE_CSE_ID","").strip()
    if not key or not cx: return [],"skipped",["google_cse_credentials_missing"]
    rows,warnings,status=[],[],"completed"
    for seed in seeds[:limit]:
        time.sleep(0.35)
        url="https://www.googleapis.com/customsearch/v1?"+urllib.parse.urlencode({"cx":cx,"q":seed,"num":10})
        try:
            data=request_json(url,headers={"x-goog-api-key":key},timeout=25)
            for item in data.get("items",[]):
                rows.append({"query":seed,"title":item.get("title"),"snippet":item.get("snippet"),"url":item.get("link"),
                    "source_type":"observed_serp","channel":"google_custom_search","retrieved_at":utc_now()})
        except Exception as exc:
            status="partial" if rows else "failed"; warnings.append("google_cse:"+safe_error(exc))
    return rows,status,warnings

def jina_reader(urls):
    if not urls: return [],"not_applicable",[]
    key=os.getenv("JINA_API_KEY","").strip(); rows,warnings,status=[],[],"completed"
    for source in unique(urls)[:100]:
        headers={"Accept":"text/plain"}
        if key: headers["Authorization"]="Bearer "+key
        try:
            body=request_bytes("https://r.jina.ai/"+source,headers=headers,timeout=45).decode("utf-8",errors="replace")
            title=re.search(r"(?im)^Title:\s*(.+)$",body)
            rows.append({"source_url":source,"page_title":title.group(1).strip() if title else None,
                "content":body,"content_chars":len(body),"channel":"jina_reader","retrieved_at":utc_now()})
        except Exception as exc:
            status="partial" if rows else "failed"; warnings.append("jina_reader:"+safe_error(exc))
    return rows,status,warnings

def apify_actor(seeds,task_input):
    token,actor=os.getenv("APIFY_API_TOKEN","").strip(),os.getenv("APIFY_ACTOR_ID","").strip()
    if not token or not actor: return [],{"status":"skipped","actor_id_configured":bool(actor)},["apify_credentials_or_actor_missing"]
    try:
        actor_input=dict(task_input or {})
        if not actor_input:
            raw=os.getenv("APIFY_ACTOR_INPUT_JSON","").strip()
            if raw: actor_input=json.loads(raw)
        if not actor_input: return [],{"status":"skipped","actor_id_configured":True},["apify_actor_input_missing"]
        if "queries" in actor_input: actor_input["queries"]=seeds
        budget=max(.1,min(float(os.getenv("APIFY_BUDGET_USD","5")),5.0))
        actor_path=urllib.parse.quote(actor,safe="~")
        started=request_json(f"https://api.apify.com/v2/acts/{actor_path}/runs?maxTotalChargeUsd={budget:g}",
            "POST",{"Authorization":"Bearer "+token},actor_input,45)
        run=started.get("data",{}); run_id=run.get("id")
        if not run_id: return [],{"status":"failed"},["apify_run_id_missing"]
        final=run; deadline=time.time()+min(int(os.getenv("APIFY_WAIT_SECONDS","180")),300)
        while time.time()<deadline:
            if final.get("status") in {"SUCCEEDED","FAILED","ABORTED","TIMED-OUT"}: break
            time.sleep(5)
            final=request_json("https://api.apify.com/v2/actor-runs/"+urllib.parse.quote(run_id),
                headers={"Authorization":"Bearer "+token}).get("data",{})
        if final.get("status")!="SUCCEEDED":
            return [],{"status":"partial","run_id":run_id,"actor_status":final.get("status"),"budget_limit_usd":budget},["apify_run_not_succeeded_or_timeout"]
        dataset=final.get("defaultDatasetId")
        if not dataset: return [],{"status":"partial","run_id":run_id},["apify_dataset_id_missing"]
        items=request_json(f"https://api.apify.com/v2/datasets/{urllib.parse.quote(dataset)}/items?clean=true&format=json&limit=1000",
            headers={"Authorization":"Bearer "+token},timeout=60)
        if not isinstance(items,list): items=[]
        return items,{"status":"completed","run_id":run_id,"dataset_id":dataset,"items_fetched":len(items),
            "actor_status":final.get("status"),"budget_limit_usd":budget,"actual_cost_usd":final.get("usageTotalUsd")},[]
    except Exception as exc:
        return [],{"status":"failed","actor_id_configured":True},["apify:"+safe_error(exc)]

def dedupe_rows(rows):
    seen,out=set(),[]
    for row in rows:
        key=(str(row.get("keyword","")).casefold(),str(row.get("source_type","")))
        if key not in seen: seen.add(key); out.append(row)
    return out

def write_csv(path,rows,fields):
    with path.open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); writer.writeheader(); writer.writerows(rows)

def run(input_path,output_dir):
    task=json.loads(input_path.read_text(encoding="utf-8"))
    mode,subject=task.get("research_mode","general"),str(task.get("research_subject","")).strip()
    if mode not in {"vehicle","competitor","general"} or not subject: raise ValueError("invalid research mode or subject")
    seeds=unique([str(x) for x in task.get("seed_queries",[]) if str(x).strip()]) or [subject]
    urls=[str(x) for x in task.get("source_urls",[]) if str(x).startswith(("https://","http://"))]
    locale=task.get("locale","en-US"); hl,_,gl=locale.partition("-")
    limit=max(1,min(int(task.get("max_queries",50)),100)); output_dir.mkdir(parents=True,exist_ok=True)
    auto,auto_s,auto_w,auto_rounds=google_autocomplete(seeds,hl or "en",gl or "US",limit)
    expanded_terms=unique(seeds+[row["keyword"] for row in auto])
    serp,serp_s,serp_w=google_cse(expanded_terms,limit)
    discovered_urls=urls+[row.get("url","") for row in serp if row.get("url")][:20]
    pages,jina_s,jina_w=jina_reader(discovered_urls)
    actor_items,apify_meta,apify_w=apify_actor(expanded_terms[:limit],task.get("apify_actor_input"))
    seed_rows=[{"keyword":s,"source_type":"user_input","channel":"user_input","query_seed":s,
        "locale":locale,"rank":None,"source_url":None,"retrieved_at":utc_now()} for s in seeds]
    observations=dedupe_rows(seed_rows+auto); warnings=auto_w+serp_w+jina_w+apify_w
    manifest={"runner_version":"1.0.0","skill_version":"3.1.0","generated_at":utc_now(),
        "research_mode":mode,"research_subject":subject,"market":task.get("market"),
        "source_status":{"autocomplete":auto_s,"google_cse":serp_s,"jina":jina_s,"apify":apify_meta.get("status","skipped")},
        "counts":{"seed_keywords":len(seed_rows),"observed_autocomplete":len(auto),"serp_results":len(serp),"jina_pages":len(pages),"apify_items":len(actor_items)},
        "autocomplete_expansion":auto_rounds,
        "apify":apify_meta,"warnings":warnings,"credential_policy":"Secrets are environment-only; values are never written to artifacts."}
    artifacts={"keyword-observations.json":observations,"google-serp-results.json":serp,"jina-pages.json":pages,
        "apify-items.json":actor_items,"execution-manifest.json":manifest}
    for name,data in artifacts.items(): (output_dir/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    write_csv(output_dir/"keyword-observations.csv",observations,
        ["keyword","source_type","channel","query_seed","locale","rank","source_url","retrieved_at"])
    print(json.dumps({"status":"ok","counts":manifest["counts"],"source_status":manifest["source_status"]},ensure_ascii=False))
    return 0

def main():
    p=argparse.ArgumentParser(); p.add_argument("--input",required=True,type=Path); p.add_argument("--output",default=Path("output"),type=Path)
    a=p.parse_args(); return run(a.input,a.output)

if __name__=="__main__":
    try: raise SystemExit(main())
    except Exception as exc:
        print(json.dumps({"status":"failed","error":safe_error(exc)},ensure_ascii=False),file=sys.stderr); raise SystemExit(1)
