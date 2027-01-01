# Alibaba 后台 CSV / Excel 导入规则

## 支持格式
- CSV：UTF-8、UTF-8 BOM、GBK/GB18030；自动检测失败时提示用户选择编码。
- Excel：XLSX、XLS；检查所有工作表。
- 不修改原始文件；导入后保留文件名、工作表、行号、统计周期和导入时间。

## 标准字段

| 标准字段 | 中文别名示例 | 英文别名示例 |
|---|---|---|
| keyword | 搜索词、关键词、关键词文本 | Search Term, Keyword |
| impressions | 曝光量、展现量 | Impressions |
| clicks | 点击量、点击次数 | Clicks |
| ctr | 点击率 | CTR |
| inquiries | 询盘数、询盘量 | Inquiries |
| spend | 花费、消耗、费用 | Spend, Cost |
| conversions | 转化数、转化量 | Conversions |
| date_range | 统计周期、日期范围 | Date Range, Period |
| market | 国家、市场 | Country, Market |
| product_id | 商品ID、产品ID | Product ID, Item ID |

字段映射必须保留原始列名。未识别列不得丢弃，应进入 unmapped_columns。

## 校验
- keyword 为空的行进入 rejected_rows。
- impressions、clicks、inquiries 等计数不得出现负数。
- clicks > impressions 时标记异常，不擅自修正。
- CTR 同时存在时，按 clicks/impressions 重新计算校验；差异超出容差时保留两者并标记 ctr_mismatch。
- 0 impressions 时 CTR 为 null，不能除零。
- 不同日期范围的数据分开存储。
- 重复行按关键词、日期范围、市场、商品维度识别；保留原始行并记录去重策略。

## 指标计算
CTR = clicks / impressions × 100%，仅在 impressions > 0 时计算。
Inquiry rate = inquiries / clicks × 100%，仅在 clicks > 0 时计算。
Conversion rate = conversions / clicks × 100%，仅在 clicks > 0 且 conversions 存在时计算。

后台报表字段定义可能随报表类型变化，必须以实际导出文件说明为准，不将不同口径的报表直接合并。
