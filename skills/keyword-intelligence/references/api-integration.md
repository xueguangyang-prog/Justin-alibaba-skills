# API 集成规范

## 凭据输入

每次任务由用户按需提供：
- Apify：APIFY_API_TOKEN
- Jina：JINA_API_KEY

只在当前任务的执行上下文中使用。不得持久化、回显、写入文件、URL query、日志或 Git。若运行环境无法安全接收凭据，应停止该 API 调用并提示用户使用安全方式，不得假称调用成功。

## Jina Reader

- Base endpoint：`https://r.jina.ai/`
- 常见调用形式：将目标公开 URL 作为 Reader 路径，并通过 Authorization Bearer header 传递 Key。
- 仅用于允许访问的公开页面正文提取。
- 记录 source_url、retrieved_at、page_title、extraction_status、evidence_excerpt。
- 处理 429、5xx、超时：有限重试并退避；仍失败则 warning + 跳过。
- 避免重复读取相同 URL；缓存键至少包含规范化 URL 和内容版本/采集时间。
- 不把 Reader 输出当作事实；每个参数必须关联来源证据。

## Apify

通过 Apify API 启动已审查的 Actor，读取 Run 状态与 Dataset。Actor ID 作为配置/任务参数提供，不在代码中假定固定 Actor。
- Google SERP Actor：用于普通 Google 结果与 site:alibaba.com 结果。
- Alibaba Actor：仅在确认 Actor 的用途、输入 schema、访问范围、条款与成本后使用。
- 每次记录 actor_id、run_id、dataset_id、items_fetched、items_failed、estimated_cost_usd、actual_cost_usd（无法取得则 null）。
- 先去重和过滤，再付费抓取。
- 默认单次预算护栏为 USD 1；这是 Skill 的初始安全上限，不是 Apify 官方价格。超过预算先征求用户确认。
- 默认 maxItems 需按 Actor 输入 schema 设定；不得向不同 Actor 盲目传递相同参数。
- 不绕过认证、验证码、访问控制或反爬机制。

## Google Autocomplete

优先使用无需 API Key 的公开联想入口。遵守服务条款、合理限频和退避。接口不可用时保留种子词并继续后续流程。记录查询种子、原始联想词、联想序号和采集时间。

## 费用与错误

所有费用均应来自 Actor 账单/运行数据或明确标注为 estimate。无法确定时为 null。错误分类建议：rate_limited、timeout、blocked、invalid_credentials、actor_schema_error、budget_exceeded、source_unavailable、parse_error。
