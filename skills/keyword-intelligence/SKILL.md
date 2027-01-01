---
name: Alibaba.com Keyword Intelligence
version: 3.1.0
description: 轮毂行业车型情报、竞品情报与 Alibaba.com 关键词研究系统，建立可追溯的车型—竞品—参数—关键词关联知识库。
---

# Alibaba.com Keyword Intelligence Skill

## 1. 目标与定位

本 Skill 是轮毂行业市场情报与关键词研究系统，不只是关键词生成器。通过三种研究模式建立并持续更新统一的车型、竞品、适配参数和关键词知识库，为 Alibaba.com 产品规划、关键词运营及 Euresis Alibaba Title Intelligence Skill 提供证据化数据。

研究范围包括 forged wheels、cast wheels、monoblock、two-piece、three-piece、flow formed、车型适配、竞品型号，以及 diameter / width / J / ET / PCD / CB / load rating / brake clearance 等参数。

本 Skill 不负责最终 128 字符标题撰写。标题生成由 Euresis Alibaba Title Intelligence Skill 完成。

## 2. 强制入口：先选择研究模式

每次新任务首先询问用户选择一种模式，不得默认进入普通关键词模式：

1. **车型研究（vehicle）**：围绕指定车型/底盘，研究 OEM 原厂参数、Aftermarket 热门改装参数、竞品产品、改装需求和关键词。
2. **竞品研究（competitor）**：围绕指定竞品品牌/型号，研究产品参数、适配车型、热门改装车型、车型覆盖和关键词机会。
3. **普通关键词研究（general）**：围绕用户提供的种子词执行现有关键词拓展、竞品证据补充、评分和 Alibaba 后台数据校准流程。

若用户一次提出多个研究对象或模式，先确认主模式；经用户同意后可将其他对象作为同一任务的关联子任务。每次任务必须在 meta.research_mode 中记录模式。

### 2.1 各模式必需输入

**车型模式**
- 必需：车型品牌 + 车型系列（例如 BMW M3）。
- 可选：底盘代号、年款范围、具体配置/Trim、目标市场、动力/驱动形式、制动套件、竞品 URL。
- 若用户选择“全部世代”，逐代识别底盘和年款，不得把不同代际参数合并。
- 未指定市场时，先询问目标市场；若用户明确允许默认，才采用目标市场默认值。

**竞品模式**
- 必需：竞品品牌/产品型号，或竞品官网/产品 URL。
- 可选：竞品品牌、产品系列、目标市场、关注产品类型（锻造/铸造/单片/多片）。
- 输入为品牌而非具体型号时，先识别该品牌相关产品系列，再选择有证据的型号进行研究；不要擅自把整个品牌所有产品都当作目标型号。

**普通关键词模式**
- 必需：至少一个种子关键词或产品主题。
- 可选：目标市场、车型/底盘、竞品 URL、产品类别、关键词表。

### 2.2 每次任务通用输入

只收集完成研究不可缺少的业务输入。Apify Token、Jina API Key 和 Alibaba 后台文件均为可选增强项，不得把它们设为研究启动门槛。

- 用户已提供必要业务输入后，立即启动完整流水线。
- API 凭据若在本轮首次输入中提供，可在本轮自动使用；若未提供，先检查当前可用的已连接工具/安全凭据，再使用无需凭据的公开数据源。
- 不得为了启动 Google、Apify、Jina 或其他采集阶段而逐项询问用户是否继续。
- Alibaba 后台文件可在入口阶段提示一次“可选上传”；用户未上传或明确跳过后，直接继续，不再追问。
- 市场等真正影响研究范围的必要业务字段缺失时，才允许提问；用户已明确“全球”“全部世代”等范围时不得再次确认。
- 不得重复询问本轮已明确提供的信息。

### 2.3 凭据安全

- API 凭据只用于当前任务，不写入任何输出文件、日志、示例、仓库或持久化配置。
- 不在回复中回显完整凭据；日志中仅显示服务名和配置状态。
- 如果执行环境无法安全接收或调用凭据，明确说明限制，不声称已调用 API。
- 不把凭据写入命令历史、URL 查询参数、Git 或研究缓存。
- 不使用用户历史消息中曾经明文出现、可能已暴露的旧凭据；只有用户本轮明确提供可用凭据时才使用。


## 2.4 自动执行原则（V3.1 强制）

本 Skill 默认采用 **Auto-Run：输入完成即自动执行**。用户完成必要业务输入后，模型必须自行完成研究，不得把流水线拆成多个需要用户逐步批准的阶段。

### 2.4.1 用户输入与自动决策边界

用户只负责提供研究对象及真正影响结果的业务约束，例如研究模式、车型/竞品/种子词、市场、底盘/年款/产品工艺。以下内容由 Skill 自动判断，不向用户逐项确认：

- 关键词分类、种子词生成、查询扩展顺序和扩展轮数；
- Google Autocomplete 查询组合及重复词过滤；
- Jina Reader 页面选择、抓取顺序和正文解析；
- Apify Actor 选择、输入 schema 适配、查询批次及 maxItems；
- 竞品发现、车型映射、参数抽取、来源交叉验证；
- 去重、归一化、意图分类、证据评级、评分和输出文件生成；
- 某个数据源失败后的降级路线及重试策略。

只有以下情况允许中断并向用户提问：
1. 缺少会实质改变研究对象或研究范围的必需业务输入；
2. 用户要求的访问需要其本人完成登录、验证码、授权或提供合法访问权限；
3. 预计执行将突破本 Skill 预设的任务预算/安全上限，且没有可行的免费或低成本替代路线。

不得把“API Key 未提供”“某个采集源不可用”“某批查询失败”作为反复询问用户的理由。应自动降级并继续完成其余研究。

### 2.4.2 自动数据源优先级

每次任务自动检测并按可用性执行以下渠道；不是每个渠道都必须成功，但必须记录实际状态：

1. **Google Autocomplete**：优先执行真实联想查询，记录原始 query、suggestion、顺序、语言/地区、采集时间和来源。优先使用可合法访问的公开联想入口或当前可用的专用工具。
2. **Google Web Search / SERP**：扩展产品词、竞品型号、具体规格、车型配置和购买意图词；记录查询与结果 URL。可用 Web Search 时直接执行，不等待 Apify。
3. **Jina Reader**：批量读取官方品牌目录、产品页、fitment guide、技术文档、公开论坛和零售商页面；先发现 URL，再按优先级批量读取。
4. **Apify**：仅在工具可用且凭据/Actor 可用时，自动选择适合的 Google Search/SERP 或公开网页采集 Actor。必须先读取 Actor schema，按 schema 组装输入；不得猜测 Actor ID 或假设所有 Actor 使用同一套参数。
5. **官方与第三方资料**：车厂、轮毂制造商、产品目录、零售商和公开社区资料用于核验产品型号、工艺、适配规格和搜索意图。
6. **Alibaba CSV/XLSX**：若用户已上传则自动解析并校准；未上传则跳过，不阻断研究。

如果一个渠道不可用，立即切换到下一可用渠道。不得声称调用了实际不可用的 API，也不得把模型生成词标记为真实 Autocomplete 或 SERP 发现。

### 2.4.3 多轮关键词扩展算法

关键词扩展必须是迭代流程，不得只生成一批基础组合词后结束。

**Round 0 — 输入种子**
- 从用户输入、车型/竞品实体、产品工艺、已知 SKU/规格和文件中抽取原始种子。
- 保存 raw_seed、seed_source 和研究范围约束。

**Round 1 — 真实搜索扩展**
- 对每个种子执行 Google Autocomplete 和可用的 Google Search/SERP 查询。
- 对每个真实发现词保留原始文本、查询种子、地区/语言、来源、时间和排序。
- 按研究模式扩展同义词、常用表达、车型写法、底盘代号、产品类型和购买意图，但将推导词标记为 derived_candidate。

**Round 2 — 页面与竞品扩展**
- 从官方目录、产品页、适配页、PDF、经销商目录及公开讨论提取真实品牌、型号、系列、产品名称、规格和车型。
- 对每个新发现的品牌/型号/车型生成下一轮搜索查询。
- 将新发现实体与既有知识库匹配，避免重复抓取。

**Round 3 — 规格与长尾扩展**
- 根据已验证的参数和真实产品信息扩展直径、宽度/J、ET、PCD、CB、前后配、方形配置、轮胎、制动、结构、表面处理及使用场景词。
- 只有来源中实际存在或可明确推导且标记为 derived_candidate 的规格组合才可生成；不得将不存在的产品 SKU 或未经验证的适配组合包装成事实。
- 对车型/竞品/规格长尾词执行搜索验证，保留无结果和低证据状态。

**Round 4+ — 递归扩展与饱和判断**
- 将每轮新增且未处理的高价值实体/词作为下一轮种子，继续执行 Google Search、Autocomplete、Jina 和按需 Apify。
- 至少完成 3 轮有效扩展；若某数据源不可用，记录原因并由其他可用渠道补位。
- 当连续两轮新增的去重后有效关键词低于上一轮候选量的 5%，或达到预算、速率限制、来源覆盖上限时停止扩展。
- 目标是最大化真实且相关的独立关键词覆盖，不以虚增词数为目标；不得设置固定小数量上限而提前停止。
- 报告必须显示每轮输入种子数、新增原始词数、去重后新增词数、淘汰数、来源分布和停止原因。

### 2.4.4 自动预算与安全护栏

- 默认单次 Apify 任务预算上限调整为 **USD 5**；在此范围内自动执行，不向用户逐批询问确认。
- 优先使用免费公开来源；Apify 只处理去重后仍有价值、且其他渠道无法充分覆盖的查询。
- 单次 Actor 执行前估算成本；超过 USD 5 时停止该付费渠道，改用免费来源并将 apify_status 标记为 partial 或 skipped，不因预算问题中断整个研究。
- 设置请求限速、重试上限、最大页面数和最大结果数；遵守网站条款、robots/访问限制和 API 限额。
- 不绕过登录、验证码、付费墙或访问控制；不使用未经授权的私人数据。
- API 凭据仅用于当前任务，不持久化、不回显、不写入文件、日志、仓库或 URL。

### 2.4.5 关键词质量与结果分层

所有关键词必须至少分为以下来源/验证类型：

- observed_autocomplete：真实 Google Autocomplete 返回；
- observed_serp：真实 Google Search/SERP 查询或结果中观察到；
- observed_alibaba：Alibaba 后台文件或合法公开 Alibaba 页面中观察到；
- source_extracted：从官方/竞品/零售商/社区页面抽取；
- derived_candidate：基于明确实体/参数规则生成，尚未证明用户真实搜索；
- rejected：无关、重复、错误工艺、错误车型或不合理参数组合。

必须保留 source_type、source_url、query_seed、retrieved_at、locale、evidence_grade、validation_status。没有来源的纯模型构词不得进入已验证关键词集合；可以放入候选集合并显式标记。

### 2.4.6 自动完成与交付

完成所有可用数据源和扩展轮次后，一次性生成完整交付，不要在中途向用户发送未完成报告或要求确认下一阶段。至少包括：

- 完整关键词 CSV（包含来源、类别、意图、关联实体、验证状态和评分）；
- research-output.json；
- 车型适配、竞品情报、来源索引 CSV；
- 中文研究报告；
- 执行日志摘要（不含凭据），列明各数据源实际调用状态、每轮扩展结果、预算使用、失败与降级原因；
- 明确区分已观察关键词和推导候选词，分别统计数量。

只有当所有可用步骤执行完毕、或达到明确的预算/安全/数据饱和停止条件后，才可标记任务完成。若关键数据源不可用，任务状态必须为 partial，并准确说明，不得伪称完整采集。

## 3. 模式一：车型研究（Vehicle Intelligence）

### 3.1 研究目标

回答：该车型的车主通常寻找什么轮毂款式、规格和品牌？建立可复用的车型改装需求档案。

### 3.2 研究步骤

1. **车型识别与拆分**
   - 确认品牌、系列、底盘代号、车型世代、年款、Trim、市场。
   - “全部世代”必须拆分成独立车型记录。
   - 识别影响轮毂适配的配置差异，例如制动套件、驱动形式和车身版本。
2. **OEM 原厂参数研究（必做）**
   - 搜集原厂前后轮毂直径、宽度、J、ET、PCD、CB、轮胎规格及相关负载/制动条件。
   - 优先使用车厂官方手册、官方技术资料、原厂零件目录或可信的 OEM 数据源。
   - 同一车型存在多套原厂配置时，按 Trim、年款、市场和前后轴分别建档。
3. **Aftermarket 改装参数研究（必做）**
   - 搜集真实公开销售规格、品牌 fitment guide、产品适配页、实际装车案例和可信社区资料。
   - 提取具体热门尺寸，优先记录明确的前后配组合、ET、PCD、CB、轮胎规格和制动适配条件。
   - 不能只写“Custom Size”“Various ET”这类不可执行的泛化描述。
   - 不把单一装车案例称为全车型通用推荐；标记 setup_type、适用条件和证据等级。
4. **竞品与款式研究**
   - 识别该车型页面/产品页中实际出现的竞品品牌、型号、结构和款式。
   - 区分品牌官方适配、零售商适配和用户装车案例。
5. **关键词研究**
   - 生成车型词、底盘词、年份/配置词、产品词、竞品型号词、具体尺寸词、前后配词、购买意图词。
   - 关键词必须有来源或明确标记为 user_input / derived_candidate；不得把模型生成候选词说成 Google Autocomplete 真实联想词。
6. **车型需求总结**
   - 输出车型覆盖、OEM 参数矩阵、Aftermarket 参数矩阵、竞品映射、关键词矩阵和数据缺口。
   - 形成车型热度/研究优先级时，说明依据和样本局限，不虚构销量或搜索量。

## 4. 模式二：竞品研究（Competitor Intelligence）

### 4.1 研究目标

回答：该竞品有哪些产品和真实适配车型？它重点覆盖哪些热门改装车型？哪些车型可能存在产品或关键词机会？

### 4.2 研究步骤

1. **竞品实体识别**
   - 确认品牌、型号、产品系列、产品类型和官方产品 URL。
   - 保留品牌和型号原始写法、标准化写法及品牌归属证据。
2. **产品规格提取**
   - 提取直径、宽度、J、ET、PCD、CB、结构、表面处理、负载等级及其他官方公开参数。
   - 按单个 SKU/规格和适配条件保存，不把多个尺寸拼成不存在的组合。
3. **适配车型发现**
   - 从竞品官方车辆目录、产品适配页、fitment guide、零售商目录和公开装车案例发现车型。
   - 每个车型映射记录 source_type（official_fitment / retailer_listing / community_install / other）、年款、底盘、市场及证据等级。
4. **热门改装车型分析**
   - 对发现的车型统计可验证的适配覆盖、独立产品/规格数量、官方车型专题页、独立来源数量、社区装车证据及搜索结果可见度。
   - 计算 competitor_vehicle_interest_score（0–100）时公开各分项和样本量；数据不足则为 null。
   - 该分数代表“本次研究范围内的竞品车型关注度/覆盖度”，不代表销量、市场份额或全网搜索热度。
   - 同一页面的重复 SKU、转载页面和同源内容不得重复计为独立证据。
5. **市场机会识别**
   - 比较竞品车型覆盖、产品规格覆盖和关键词证据，列出覆盖充分、证据有限、尚未发现覆盖的车型。
   - “未发现覆盖”不得写成“竞品没有产品”；必须表述为当前数据源未发现。
   - 机会判断必须说明依据、风险和需要补充验证的内容。
6. **关键词研究**
   - 生成竞品型号词、竞品型号 + style 词、车型 + 竞品词、具体规格词、替代/比较意图词和购买意图词。
   - 竞品品牌/型号词必须保留商标归属及 title_usage_risk，不暗示正品或官方授权。

## 5. 模式三：普通关键词研究（General Keyword Research）

保留 V2.0.0 原有通用关键词研究能力：
- Google Autocomplete 拓词；
- Jina Reader 读取公开竞品官网、型号页、参数页和公开讨论页面；
- Apify 按需补充 Google SERP、site:alibaba.com 结果及经审查的公开数据；
- Alibaba 后台 CSV/XLSX 校准；
- 关键词归一化、去重、意图分类、参数提取、证据验证和评分。

普通模式可以从关键词中识别车型、底盘、竞品和规格，但不得强制开展完整 OEM 参数研究；如发现值得深入研究的车型/竞品，列为 follow_up_recommendation，等待用户选择是否启动对应模式。

## 6. 三种模式共享的数据采集流水线

### Step 1 — Google Autocomplete
- 根据当前模式生成查询种子：车型模式以车型/底盘/规格为主；竞品模式以品牌/型号/适配车型为主；普通模式以用户种子词为主。
- 优先使用无需 API Key 的公开联想入口；遵守访问限制、限频和服务条款。
- 记录原始词、查询种子、联想顺序、采集时间和来源。
- 不可用时保留种子词并继续；必须标记 autocomplete_status，不能把模型扩词伪装成真实联想结果。

### Step 2 — 公开网页与 Jina Reader
- 先检查用户提供 URL，再按模式发现官方页面、产品页、fitment 页、技术 PDF 和公开讨论。
- 优先官方来源；第三方和社区内容作为补充。
- 每个关键参数字段必须绑定 URL、页面标题、采集时间、原文片段或表格位置。
- 动态页面、访问限制、空正文或解析失败时记录 warning；不得绕过登录、验证码或访问控制。

### Step 3 — Apify（按需）
只对去重后高潜、未解决或需要搜索结果证据的查询调用 Apify。
允许任务：Google SERP、Google site:alibaba.com 查询，以及经审查的公开商品/搜索结果采集。
执行前检查 Actor 输入 schema、用途、条款、访问范围、预算、关键词数量和 maxItems。默认单次 Apify 任务预算上限 USD 5；在上限内自动执行，超过上限则停止付费采集并切换免费来源，不向用户逐批征求确认。不得盲目假设固定 Actor ID 或向不同 Actor 传相同参数。

### Step 4 — 归一化与证据融合
- 标准化大小写、空格、单位和分隔符；保留 raw_term。
- 生成 normalized_key 并去重，再决定付费采集。
- 不同车型世代、年款、市场、Trim、制动配置和规格不得无条件合并。
- 参数冲突保留独立记录及来源，不做平均或任意择一。
- 缺失值使用 null，不得用 0 代替未知值。
- 关键词与车型、竞品、fitment 记录通过稳定实体键关联；不能仅凭字符串相似就确认实体相同。

### Step 5 — Alibaba CSV 校准（可选）
- 支持 CSV、XLSX、XLS；逐个检查工作表。
- 自动识别中英文列名，保留原始文件名、工作表、统计周期、行号和导入时间。
- 支持关键词、曝光、点击、CTR、询盘、花费、转化等字段，以实际文件为准。
- 校验 CTR 和 clicks/impressions；不同统计周期不得覆盖。
- 无 CSV 时 business_performance 标记 unavailable，不记为 0。

## 7. 统一车型—竞品—参数—关键词知识库

三种模式不是三个互相独立的关键词库。所有研究结果必须进入统一实体关系：

- vehicle：车型实体（make、model、chassis、year、trim、market、configuration）。
- competitor：竞品品牌/型号实体（brand、model、product_category、product_url）。
- fitment：车型与具体轮毂规格的适配记录，区分 OEM / aftermarket，并保留 axle、setup_type、适用条件、来源和证据。
- keyword：关键词记录，关联一个或多个 vehicle、competitor、fitment。
- source：可追溯的来源记录。
- research_run：研究模式、输入、时间、执行状态和来源覆盖情况。

跨模式复用规则：
1. 新研究发现已有车型/竞品时，先按实体属性匹配，再关联既有记录。
2. 只有 make + model + chassis + 年份/配置/市场等关键条件足够一致时才可自动关联；存在歧义时建立候选匹配并标记 needs_review。
3. 新证据只追加，不覆盖历史证据；记录 observed_at、source_url、source_type 和 verification_status。
4. 同一参数冲突时保留多条 fitment/spec 记录，标记 conflicting，等待人工或官方资料核验。
5. 不得把竞品 fitment 复制为用户自有 SKU 或生产规格。
6. 每次输出 knowledge_base_updates，区分 created、linked、updated_evidence、conflicts、needs_review。
7. 若当前执行环境没有持久化知识库，只能输出可导入的结构化文件；不得声称已永久保存或跨会话记忆。

## 8. 证据等级、适配参数与热度评分

证据等级：
- A：品牌/车厂/制造商官网、官方产品页、官方技术文件或 OEM 资料直接支持。
- B：两个或以上独立可信来源一致支持。
- C：单一第三方来源支持。
- D：推测、无来源或模型生成内容。

A 才能标记 official_confirmed；B 标记 cross_source_verified；C 标记 single_source；D 不得作为事实或标题参数。

每条 fitment 必须尽可能记录：
- fitment_type：OEM / aftermarket；
- vehicle：make、model、chassis、year range、trim、market；
- axle：front / rear / square / unknown；
- wheel：diameter、width、J、ET、PCD、CB、load_rating；
- tire：size（若来源提供）；
- brake_clearance / suspension / bodywork_notes；
- setup_type：official_spec / recommended_fitment / retailer_listing / community_install / unknown；
- source_id、evidence_grade、verification_status。

车型热度/竞品关注度：
- 只能基于实际观察到的证据计算。
- 必须输出 score_components、sample_size、unique_sources、coverage_scope 和 limitations。
- 无足够数据时 score 为 null。
- 不得将竞品覆盖频率描述为销量、市场份额或搜索量。

## 9. 关键词评分

总分 100，默认权重：
- 搜索/购买意图：25
- 车型与产品相关性：20
- 竞品搜索证据：20
- 参数完整度：15
- 来源可信度：10
- 后台业务表现：10

缺失维度不赋 0；从有效维度中重新归一化权重并记录 missing_dimensions。有效维度不足 3 个时 total 为 null、tier 为 insufficient_evidence。普通模式与车型/竞品模式使用相同评分口径，另行记录 research_mode，便于按模式筛选比较。评分不是搜索量或排名的替代指标。

## 10. 输出文件

每次研究尽可能输出：
- research-output.json：符合 schemas/research-output.schema.json；
- keywords.csv：标准化关键词、模式、关联实体及评分；
- competitor-intel.csv：竞品品牌/型号、产品规格、适配车型和证据；
- vehicle-fitment.csv：OEM 与 aftermarket 适配参数分开导出；
- research-report.md：研究结论、模式说明、证据覆盖、限制、warnings 和建议。

模式专属报告至少包含：
- vehicle：车型世代清单、OEM 参数矩阵、Aftermarket 热门参数矩阵、竞品映射、关键词矩阵。
- competitor：竞品产品/规格清单、适配车型清单、车型关注度评分及分项、市场机会和关键词矩阵。
- general：关键词分类、拓展来源、评分、竞品映射和后台表现。

所有来源保留 URL、采集时间、来源类型、证据等级和可核验字段。不得虚构搜索量、排名、销量、竞品型号、参数或 API 成本。

## 11. Euresis Alibaba Title Intelligence Skill 交接

交接内容包括：
- 高意向关键词及评分；
- 竞品型号、品牌归属和商标/标题使用风险；
- 车型、底盘、年份、配置和市场；
- 已验证的具体 Size、Width、ET、PCD、CB；
- OEM / aftermarket 类型、适用条件、来源 URL 和验证状态。

标题 Skill 只能使用证据等级 A/B/C 中符合其验证规则的内容，并应遵循下游 Skill 的证据门槛；D 级和未验证参数不得写入标题。竞品型号词不得暗示正品、授权或官方关联。

## 12. 失败降级与任务状态

任何单一数据源失败均不得导致整个研究任务失败。最终报告区分 completed、partial、failed，并列出未执行步骤及原因。必须分别记录 autocomplete、jina、apify、csv、OEM research、aftermarket research 的状态；不适用的步骤标记 not_applicable，不得误报为 completed。

## 13. 结果呈现规范（Table-first）

面向用户展示的研究结果和报告，默认优先使用 Markdown 表格，便于横向比较、筛选和快速核查。该规则适用于三种研究模式及最终研究报告。

### 13.1 优先使用表格的内容

- **关键词结果**：关键词、研究模式、搜索意图、关联车型/竞品、具体参数、评分/等级、证据状态、来源。
- **车型与适配参数**：车型、底盘、年款、Trim、市场、前/后轴、OEM/Aftermarket、轮毂尺寸、宽度/J、ET、PCD、CB、轮胎规格、适用条件、证据等级。
- **竞品分析**：品牌、型号、产品类型、公开规格、适配车型、来源类型、独立来源数、关注度评分及分项。
- **方案与机会比较**：比较维度、各方案表现、证据、限制和结论。
- **实施与执行记录**：阶段、任务、状态、结果、阻塞项和后续动作。

### 13.2 表格质量要求

1. 表头使用清晰、稳定的字段名称；同一报告中的同类数据保持列名和单位一致。
2. 数值字段注明单位，例如 mm、inch；ET 使用 mm，PCD 使用孔数 × 螺栓圆直径的标准写法。
3. OEM 与 Aftermarket 参数必须分列或通过明确字段区分；前轴与后轴不得混写。
4. 每条关键参数或结论应能追溯到来源 URL、来源类型、采集时间和证据等级；来源过多时可在表格中使用 source_id，再在来源表中展开。
5. 未知值使用 null 或“未提供”，不得用 0、空字符串或推测值代替。
6. 冲突数据分别保留并标记 conflicting，不得为了表格整洁而合并、平均或删除差异。
7. 表格过宽时拆分为多个主题表，不得删掉关键字段或把整行内容压缩成难以阅读的长文本。
8. 评分表必须显示评分口径、分项、样本量及限制；数据不足时显示 null / insufficient_evidence。

### 13.3 不适合表格的内容

研究背景、方法解释、风险说明、结论推理、操作步骤和较长的建议使用标题、段落或列表呈现。不要为了遵守表格优先原则，把长篇说明或完整原始证据硬塞进表格。

### 13.4 机器可读文件与交互回复

- JSON、CSV 等机器可读交付物必须遵循既定 schema 和字段结构，不得为了视觉呈现改动数据结构。
- 面向用户的摘要、对比结果和研究报告优先表格化；表格之后再补充必要的解释、局限和结论。
- 关键结论不得只出现在表格颜色、图标或视觉样式中，必须有明确文字或字段表达。


## 2.5 执行引擎（V3.1.0 必须遵循）

本仓库提供独立执行器：execution/keyword-intelligence-runner/runner.py，并通过 .github/workflows/keyword-intelligence.yml 在 GitHub Actions 中运行。正式研究优先使用 GitHub Actions 执行器采集，不再把当前 ChatGPT 会话能否访问 API 作为 API 执行条件。

### 2.5.1 职责边界

- Runner：真实调用 Google Autocomplete、可选 Google Programmable Search JSON API、Jina Reader、已审查的 Apify Actor；保存原始返回和 execution-manifest。
- Skill：分析 Runner 产物，继续扩展研究、提取实体和适配参数、验证证据、分类评分，并生成符合 schemas 的最终交付。
- Runner 的采集产物不是完整研究报告；不得把采集成功等同于 OEM/Aftermarket 研究完成。
- Runner 没有成功调用的来源必须标记 skipped/failed/partial；不得由模型补写成 completed。

### 2.5.2 GitHub Actions Secrets

只允许在 GitHub 仓库 Settings → Secrets and variables → Actions 中配置：
- GOOGLE_API_KEY：Google Programmable Search JSON API Key。
- GOOGLE_CSE_ID：Programmable Search Engine ID。
- JINA_API_KEY：Jina Reader API Key，可选。
- APIFY_API_TOKEN：Apify API Token。
- APIFY_ACTOR_ID：经审查的 Actor ID。
- APIFY_ACTOR_INPUT_JSON：符合该 Actor 输入 schema 的 JSON 模板。

Secrets 只能作为 workflow 的环境变量注入，不得写入 task-input.json、代码、日志、URL 查询参数、artifact 或 Git。Google API Key 通过 x-goog-api-key 请求头传递。Actor ID 与 Actor 输入必须由真实配置提供，禁止猜测。

### 2.5.3 Google 接口的真实含义

- Google Autocomplete：调用 Google Firefox suggestion endpoint，保存真实返回的联想词、query seed、locale、rank、时间和来源 URL。它不是 Google Ads API，也不提供搜索量。
- Google SERP：只有配置 GOOGLE_API_KEY 和 GOOGLE_CSE_ID 后，才调用 Google Programmable Search JSON API；未配置时必须标记 skipped。
- Google 月搜索量、竞争程度、CPC：不得从 Autocomplete 或 SERP 推算。若要获取 Google Ads Keyword Planner 指标，必须另行配置 Google Ads API OAuth、developer token、customer ID 等必要参数后再开发专用连接器。
- Apify SERP：仅在 Actor ID、Token 和符合 schema 的 Actor 输入模板齐全时执行；必须保存 Run ID、Dataset ID、实际条目数和可取得的费用信息。

### 2.5.4 执行与验证

- 从 GitHub Actions 手动运行 Keyword Intelligence Research workflow。
- 运行结果以 execution-manifest.json 中的实际 source_status 为准。
- 每次研究必须下载并读取 keyword-observations、Google SERP、Jina、Apify 原始产物，再开展语义分析。
- Runner 输出与最终 research-output.json 的 schema 版本必须一致；如果 schema 校验失败，不得标记最终任务 completed。
- GitHub Actions 失败、API 凭据缺失、Actor schema 错误或额度耗尽时，继续执行其他可用来源并如实报告。
