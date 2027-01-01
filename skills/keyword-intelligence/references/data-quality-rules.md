# 数据质量与证据规则

## 来源等级
- A official：制造商/品牌官网、官方技术文件。
- B corroborated：两个或以上独立可信来源一致。
- C single_source：单一第三方来源。
- D inferred：推测、无来源或模型生成。

## 状态枚举
- official_confirmed
- cross_source_verified
- single_source
- unverified
- conflicting
- rejected

## 每条关键词最低要求
每条关键词必须包含 normalized_key、sources、competitor_mappings（允许空数组）、dimensions、metrics、score、flags。sources 不得为空；若仅来自用户种子输入，source.channel 应为 user_input。

## 规范化
- 原始词 raw_term 永久保留。
- normalized_key 用于去重，不替代 raw_term。
- 统一多余空格、大小写和常见单位写法。
- 不把不同车型、年款、市场、规格合并。
- 拼写纠错应保留原词，并记录 correction_suggestion。

## 禁止事项
- 不虚构搜索量、排名、价格、成本、型号或适配参数。
- 不把缺失值填成 0。
- 不将模型推断标记为已验证。
- 不将竞品规格当作自有产品规格。
- 不输出 API 凭据。
