# Keyword Intelligence Execution Engine

本目录是 V3.1.0 Skill 的真实数据采集执行层。Skill 负责研究决策、证据判断、适配分析和最终解释；Runner 负责调用 API、保存原始返回并生成可审计执行记录。

## 数据源与边界

| 数据源 | 调用方式 | 凭据 |
|---|---|---|
| Google Autocomplete | Google Firefox suggestion endpoint | 无需 Key；不是搜索量 API |
| Google SERP | Google Programmable Search JSON API | GOOGLE_API_KEY + GOOGLE_CSE_ID |
| Jina Reader | https://r.jina.ai/{public-url} | JINA_API_KEY（可选） |
| Apify | Actor Runs API + Dataset API | APIFY_API_TOKEN + APIFY_ACTOR_ID + Actor 输入 JSON |

Autocomplete 只返回联想词，不提供搜索量。Google Programmable Search JSON API 返回搜索结果，不等同于 Google Ads Keyword Planner，也不提供月搜索量。真实月搜索量需要另行接入 Google Ads API，并完成 OAuth、开发者令牌及账户配置。

## GitHub Actions Secrets

在仓库 Settings → Secrets and variables → Actions → New repository secret 配置：

- GOOGLE_API_KEY
- GOOGLE_CSE_ID
- JINA_API_KEY
- APIFY_API_TOKEN
- APIFY_ACTOR_ID
- APIFY_ACTOR_INPUT_JSON（必须符合所选 Actor 的输入 schema）

不要把 Key 写入输入 JSON、workflow、仓库文件、命令参数或研究产物。Apify Actor 必须先由仓库所有者审查；Runner 不猜测 Actor ID 或输入 schema。若 Actor 输入模板含 queries 字段，Runner 会用本次种子词覆盖该字段。

## 手动运行

1. 打开 GitHub 仓库 Actions。
2. 选择 Keyword Intelligence Research。
3. 点击 Run workflow。
4. 选择研究模式，填写研究对象、市场、种子词、公开来源 URL 和 Google locale。
5. 运行完成后，在 Artifacts 下载结果。

## 本地运行

Python 3.11+，仅使用标准库：

    python execution/keyword-intelligence-runner/runner.py --input task-input.json --output output
    python -m unittest discover -s execution/keyword-intelligence-runner/tests -v

本地凭据放入当前进程环境变量，不要写进 task-input.json 或 shell 历史。

## 输出

- keyword-observations.json/.csv：用户种子词和真实 Autocomplete 观测。
- google-serp-results.json：Google CSE 搜索结果摘要。
- jina-pages.json：Jina Reader 提取页面。
- apify-items.json：Actor Dataset 原始条目。
- execution-manifest.json：各源真实状态、数量、警告、Apify Run/Dataset ID 和预算上限。

当前 Runner 是采集层，不伪造完整 research-output.json、fitment 或最终关键词评分。原始产物交给 V3.1.0 Skill 完成语义分析、交叉验证、分类和最终 Schema 输出。缺少凭据或服务失败时会标记 skipped/failed/partial，不会伪报 completed。

## 预算与安全

- Apify 单次预算硬上限 USD 5（Actor Run maxTotalChargeUsd）。
- Jina 页面最多 100 个；Google 查询最多 100 个。
- 不绕过登录、验证码、付费墙或访问控制。
- 产物不包含凭据；错误日志仅记录错误类别。
- Google CSE 可用性取决于 Google 项目、Programmable Search Engine 配置及 Google 当前产品政策。
