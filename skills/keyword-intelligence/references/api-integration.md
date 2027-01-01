# API 集成规范

## 凭据与运行位置

正式 API 采集通过 GitHub Actions 执行，不依赖 ChatGPT 当前会话是否能直接访问外部 API。凭据放在仓库 Settings → Secrets and variables → Actions：

- GOOGLE_API_KEY：Google Programmable Search JSON API Key。
- GOOGLE_CSE_ID：Programmable Search Engine ID。
- JINA_API_KEY：Jina Reader API Key（可选）。
- APIFY_API_TOKEN：Apify API Token。
- APIFY_ACTOR_ID：经过审查的 Actor ID。
- APIFY_ACTOR_INPUT_JSON：符合该 Actor 输入 schema 的 JSON 模板。

Secrets 通过 workflow 环境变量注入。不得写入 Git、任务 JSON、URL 查询参数、日志、artifact 或研究报告。Google API Key 通过 x-goog-api-key header 传递。不得在日志中输出请求头或完整请求对象。

## Google Autocomplete

- Endpoint：Google Firefox suggestion endpoint。
- 无需 API Key。
- 记录 query seed、原始 suggestion、rank、hl/gl locale、retrieved_at 和请求来源。
- 这是公开联想入口，不是 Google Ads API；不提供搜索量、CPC 或竞争程度。
- 遵守限频和退避；接口失败时记录状态并继续其他数据源。

## Google Programmable Search JSON API

- Endpoint：https://www.googleapis.com/customsearch/v1。
- 必须同时配置 GOOGLE_API_KEY 与 GOOGLE_CSE_ID。
- API Key 通过 x-goog-api-key header 传递；cx、q 等非凭据参数使用请求参数。
- 未配置时标记 skipped，不得声称 Google SERP 已执行。
- 该 API 返回搜索结果，不提供 Keyword Planner 的月搜索量指标。
- Google 当前产品政策、Programmable Search Engine 配置和账户配额可能影响可用性。

## Jina Reader

- Base endpoint：https://r.jina.ai/，将目标公开 URL 作为 Reader 路径。
- JINA_API_KEY 通过 Authorization Bearer header 传递；可选。
- 仅用于允许访问的公开页面正文提取。
- 记录 source_url、retrieved_at、page_title、extraction_status、evidence_excerpt。
- 对 429、5xx、超时有限重试并退避；仍失败则 warning + 跳过。
- 不把 Reader 输出直接当作事实；每个参数必须关联来源证据。

## Apify

通过 Apify API 启动已审查的 Actor，读取 Run 状态与 Dataset。Actor ID 和输入 schema 必须来自真实配置，不在代码中假定固定 Actor。

- 必需：APIFY_API_TOKEN、APIFY_ACTOR_ID、APIFY_ACTOR_INPUT_JSON。
- Actor 输入模板必须符合所选 Actor 的真实 schema；Runner 仅在模板显式包含 queries 字段时注入本次种子词。
- 记录 actor_id 是否配置、run_id、dataset_id、items_fetched、actor_status、budget_limit_usd、actual_cost_usd（无法取得则 null）。
- 默认单次预算硬上限 USD 5；这是本项目护栏，不是 Apify 官方价格。
- 不得向不同 Actor 盲目传递同一套输入参数。
- 不绕过认证、验证码、访问控制或反爬机制。

## Google Ads 搜索量（独立能力）

如需真实月搜索量、CPC 或竞争程度，必须另行开发 Google Ads API 连接器，并配置 OAuth client、refresh token、developer token、customer ID 及必要账户权限。Autocomplete、Google SERP 和普通网页搜索都不能替代这些指标。

## 状态与错误

每个数据源分别记录 completed / partial / failed / skipped / not_applicable。费用来自 Actor 账单/运行数据或明确标注 estimate；无法确定时为 null。错误类别包括 rate_limited、timeout、blocked、invalid_credentials、actor_schema_error、budget_exceeded、source_unavailable、parse_error。
