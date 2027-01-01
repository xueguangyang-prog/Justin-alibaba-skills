# 竞品情报提取规范

## 目标字段
- competitor_brand
- model_code / model_name
- product_category
- product_url
- vehicle_make / vehicle_model / chassis_code
- model_year / market
- diameter / width / j_value / offset_et / pcd / center_bore_cb
- construction / finish
- source_url / source_title / retrieved_at
- evidence_excerpt / evidence_location
- evidence_grade / verification_status

## 抽取规则
1. 优先官方品牌官网、官方产品页、技术 PDF 和明确的 fitment 表。
2. 保留型号原始写法与标准化写法。
3. 型号必须与品牌归属关联；无法确认归属时填 null 并标记待核验。
4. 不将论坛用户陈述升级为官方参数。
5. 同一型号在不同尺寸、年份或车型上的参数分别保存。
6. 竞品参数只用于市场研究和适配参考，不代表用户自有产品规格。
7. 每个关键字段必须有来源证据；无证据字段为 null。
8. 对商标、品牌和竞品型号词增加 title_usage_risk，不暗示正品、授权或兼容认证。

## 参数冲突
发生冲突时建立多个 fitment/spec 记录，记录来源和适用条件。不得取平均值或任意挑选一个值。优先请求官方资料核验。
