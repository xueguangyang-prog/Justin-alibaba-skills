# 跨模式知识库关联规范

## 目标

车型研究、竞品研究和普通关键词研究共享一套实体关系和证据体系。重复研究应累积证据，而不是生成互不相关的结果集合。

## 实体主键建议

- vehicle_entity_key：make + model + chassis_code + generation；必要时附加 year/trim/market 子键。
- competitor_entity_key：brand + canonical_model_name。
- fitment_entity_key：vehicle_entity_key + fitment_type + axle + wheel_spec + applicable_conditions。
- keyword normalized_key：规范化关键词文本；同一关键词可通过关联表连接多个车型、竞品和 fitment。

不得只凭文本近似自动合并车型。底盘、年款、市场或 Trim 冲突时标记 needs_review。

## 跨模式关联流程

1. 新研究提取实体及证据。
2. 与现有实体按结构化字段匹配。
3. 完全一致且关键属性齐全时 link_existing。
4. 有歧义时创建 candidate_link，状态 needs_review。
5. 新来源和新参数作为 evidence append，不覆盖既有来源。
6. 冲突数据并存，标记 conflicting，并输出冲突双方来源。
7. 输出 knowledge_base_updates：created、linked、updated_evidence、conflicts、needs_review。

## 持久化边界

如果运行环境没有真正可用的持久化存储，只能输出 JSON/CSV 文件作为知识库快照或增量包。不得宣称跨会话永久保存。下一次任务若用户提供旧的研究输出文件，应先校验 schema/version，再导入并执行实体匹配。

## 隐私与来源

不得将 API 凭据写入知识库。来源记录只保存必要公开 URL、页面标题、摘录、采集时间和证据元数据；遵守网站条款和版权限制。
