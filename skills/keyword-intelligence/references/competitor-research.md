# 竞品研究与热门车型映射规范（Competitor Intelligence）

## 研究目标

从竞品品牌/产品型号出发，建立“竞品产品 → 公开适配车型 → 车型覆盖证据 → 关键词 → 潜在产品机会”的可追溯关系。研究覆盖度不等于销量或市场份额。

## 竞品实体识别

记录：
- competitor_brand、competitor_model、product_series、product_category
- official_product_url、brand_domain、model_aliases
- construction（forged/cast/flow formed/unknown）
- spoke/style description、finish（有来源才填）
- brand_model_confidence、evidence_grade

若输入竞品品牌而非型号，先列出该品牌中与用户产品类别相关的系列/型号，再以证据支持的型号作为研究对象。不得凭品牌知名度臆造产品型号。

## 产品规格提取

每个 SKU/规格独立记录 diameter、width、J、ET、PCD、CB、load_rating、finish、structure、availability 等公开字段。前后轴组合、适配车型和产品变体必须保留来源关系。不同产品或不同车辆的参数不得拼接。

## 适配车型发现与来源类型

优先级：
1. 竞品官方 vehicle selector、车型专题页、fitment guide、官方技术 PDF；
2. 官方产品页明确列出的车型/规格；
3. 可信零售商适配目录；
4. 可核验的社区装车案例；
5. 搜索摘要只能作为线索，尽量打开原始页面确认。

每条映射记录：
- competitor_id、vehicle_entity_key、vehicle make/model/chassis/year/trim/market
- fitment_source_type：official_fitment / official_product_page / retailer_listing / community_install / search_discovery / other
- source_url、source_title、retrieved_at、evidence_excerpt
- evidence_grade、verification_status、fitment_parameters

## 车型关注度评分（0–100）

此分数仅代表当前研究范围内的“竞品车型覆盖与公开关注证据”，不是市场销量、份额或绝对搜索热度。

建议分项（每项 0–100，缺失不赋 0，按有效权重重归一化）：
- official_coverage：官方车型目录/官方适配页证据（权重 30）
- independent_product_coverage：独立产品/规格覆盖（权重 20）
- independent_source_diversity：独立来源多样性（权重 20）
- installation_evidence：可核验装车案例（权重 15）
- search_visibility：搜索结果可见度（权重 15）

必须输出 score、score_components、effective_weights、sample_size、unique_sources、coverage_scope、limitations。有效分项少于 3 项时 score=null。对同源转载、重复 SKU、分页重复和同一装车帖镜像去重。

## 机会判断

分为：
- well_covered：有多项独立适配证据；
- limited_evidence：存在少量证据，需继续核验；
- no_coverage_found：当前检索范围未发现证据；
- needs_review：车型匹配或来源存在歧义。

“no_coverage_found”不能写成竞品不生产/不适配。机会建议必须指出样本边界、证据缺口和下一步验证动作。

## 竞品关键词矩阵

包括：
- 品牌 + 型号；
- 型号 + style / forged wheels / wheel；
- 车型 + 竞品型号；
- 竞品型号 + 具体规格；
- 竞品型号 + 替代/比较/购买意图词。

保留品牌商标归属和 title_usage_risk；不得暗示用户产品是竞品正品、授权产品或官方关联产品。
