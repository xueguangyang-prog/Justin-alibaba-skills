# 车型研究规范（Vehicle Intelligence）

## 研究原则

车型模式的核心交付不是一组泛关键词，而是一份按车型世代、配置、市场和前后轴拆分的轮毂适配与改装需求档案。OEM 与 aftermarket 是两套独立数据，任何参数必须保留来源和适用条件。

## 车型拆分字段

- make、model、generation、chassis_code
- model_year_start、model_year_end
- trim、body_style、drivetrain、market
- brake_package、engine/variant（仅在影响适配时）
- vehicle_entity_key、match_confidence、needs_review

“全部世代”必须逐代列出，不得只研究当前款。无法确认年份或底盘时填 null 并标记待核验。

## OEM 原厂参数

按车型配置和前后轴提取：
- wheel diameter、width、J、ET、PCD、CB
- tire size、load rating（如来源提供）
- OEM part number（如来源提供）
- source_type、source_url、source_title、retrieved_at、evidence_excerpt
- evidence_grade、verification_status

来源优先级：
1. 车厂官方用户手册、技术资料、官方配件目录；
2. 车厂授权零件目录或可信 OEM 数据库；
3. 有明确原始依据的专业数据库；
4. 论坛/社区只作为线索，不作为 OEM 参数最终确认依据。

不同市场、年款、Trim、制动系统或原厂选装轮组必须分别保存。

## Aftermarket 改装参数

至少覆盖：
- 品牌官方 fitment guide 和车型专题页；
- 轮毂制造商/品牌产品详情页；
- 可信零售商具体 SKU 规格；
- 公开装车案例和改装社区。

每个 fitment 记录必须区分：
- official_spec：品牌官方明确适配规格；
- recommended_fitment：品牌/专业机构建议规格；
- retailer_listing：零售商刊载的适配；
- community_install：车主实际装车案例；
- unknown：无法判定。

参数包括前后轴直径、宽度、J、ET、PCD、CB、轮胎规格、制动间隙、是否需要改装及来源。实际装车案例不能自动升级为官方推荐。

## 热门参数识别

“热门”必须有可见证据，建议从以下证据判断：
- 官方车型专题页/适配目录出现；
- 多个独立品牌或零售商重复提供；
- 多个独立装车案例出现；
- 公开社区讨论或搜索结果反复出现；
- Alibaba 后台关键词表现（仅当用户提供数据且口径明确）。

输出每个候选 setup 的 evidence_count、unique_source_count、source_types、market_coverage、confidence。无足够证据时只称“观察到的配置”或“候选配置”，不得称“市场最热门”。

不得把不同来源、不同轴位、不同年款的规格拼成一个虚构的 staggered setup。前后轴必须来自同一适用组合或明确标记为跨来源待核验。

## 车型关键词矩阵

至少考虑：
- make + model + forged wheels
- chassis + wheels / forged wheels
- model year + wheels（仅在有价值时）
- model + aftermarket wheels
- model + wheel size / 具体规格
- model + staggered wheels
- model + 竞品型号 / style
- model + monoblock / multi-piece / lightweight / concave（以真实产品语境为准）

Autocomplete 真实结果、SERP 观察词和模型生成候选词必须分别标记来源类型。

## 最终交付

- 车型世代/配置清单；
- OEM 前后轴参数矩阵；
- Aftermarket 参数矩阵（带 setup_type 和证据）；
- 竞品品牌/型号映射；
- 车型关键词清单和评分；
- 参数冲突、数据缺口及需要人工确认的项目。
