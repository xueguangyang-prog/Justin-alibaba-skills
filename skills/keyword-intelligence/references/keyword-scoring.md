# 关键词评分模型

## 权重
| 维度 | 权重 |
|---|---:|
| 搜索/购买意图 | 25 |
| 车型与产品相关性 | 20 |
| 竞品搜索证据 | 20 |
| 参数完整度 | 15 |
| 来源可信度 | 10 |
| 后台业务表现 | 10 |

每个维度按 0–100 评分，再按权重加权。缺失维度不赋 0；从有效维度中重新归一化权重，并记录 missing_dimensions。若有效维度不足 3 个，total_score 应为 null，tier 为 insufficient_evidence。

## 维度判定
- intent：明确购买/采购/产品搜索词优于泛知识词。
- relevance：与轮毂品类、车型、目标市场相关性。
- competitor_evidence：SERP 与公开竞品商品证据的数量、独立性和匹配程度。
- parameter_completeness：具体规格字段完整度；不要求每个关键词都必须含全部参数。
- verification：来源等级 A/B/C/D 与独立交叉验证情况。
- business_performance：仅根据用户提供且口径明确的后台数据计算。

## 后台表现评分
不得仅按曝光排序。结合 CTR、询盘率、转化率、样本量与统计周期。低样本量必须降置信度。零询盘不等于无商业价值；缺失询盘列不等于零询盘。

## 输出
score.total、各维度分数、data_confidence、evidence_count、csv_coverage、missing_dimensions、scoring_version 均应输出。分数是研究优先级，不是 Google 搜索量或 Alibaba 排名。
