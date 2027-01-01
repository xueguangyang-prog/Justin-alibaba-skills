# Justin Alibaba Skills

Alibaba.com 国际站运营与内容研究相关 Skill 集合。

## Skills

### Alibaba.com Keyword Intelligence V3.0

轮毂行业市场情报与关键词研究系统，提供三种研究模式：
1. **车型研究**：按车型世代研究 OEM 原厂参数、Aftermarket 热门改装参数、竞品和关键词。
2. **竞品研究**：按竞品品牌/型号反向发现适配车型、竞品车型覆盖度和市场机会。
3. **普通关键词研究**：保留 Google Autocomplete、Jina Reader、Apify、Alibaba 后台数据校准及关键词评分流程。

三种模式共享车型—竞品—fitment—关键词知识库结构，支持跨模式关联、证据追加、参数冲突保留和结构化导出。

- 主入口：[skills/keyword-intelligence/SKILL.md](skills/keyword-intelligence/SKILL.md)
- 车型研究规范：[vehicle-research.md](skills/keyword-intelligence/references/vehicle-research.md)
- 竞品研究规范：[competitor-research.md](skills/keyword-intelligence/references/competitor-research.md)
- 跨模式知识库：[cross-mode-knowledge-base.md](skills/keyword-intelligence/references/cross-mode-knowledge-base.md)
- API 接入规范：[api-integration.md](skills/keyword-intelligence/references/api-integration.md)
- CSV 导入规范：[csv-import-rules.md](skills/keyword-intelligence/references/csv-import-rules.md)
- 评分模型：[keyword-scoring.md](skills/keyword-intelligence/references/keyword-scoring.md)
- 竞品提取：[competitor-extraction.md](skills/keyword-intelligence/references/competitor-extraction.md)
- 轮毂参数词典：[wheel-fitment-dictionary.md](skills/keyword-intelligence/references/wheel-fitment-dictionary.md)
- 数据质量规则：[data-quality-rules.md](skills/keyword-intelligence/references/data-quality-rules.md)
- 输出 Schema：[research-output.schema.json](skills/keyword-intelligence/schemas/research-output.schema.json)、[keyword.schema.json](skills/keyword-intelligence/schemas/keyword.schema.json)
- 示例：[车型模式](skills/keyword-intelligence/examples/bmw-m3-vehicle-research.json)、[竞品模式](skills/keyword-intelligence/examples/apex-vs-5rs-competitor-research.json)、[普通关键词模式](skills/keyword-intelligence/examples/general-keyword-research.json)

## 安全说明

API 凭据仅在每次任务中按需提供，不得提交到 Git、写入 Skill 文档、样例数据或研究导出文件。Alibaba 后台数据文件应在执行任务时单独上传。

## License

Apache-2.0（见 [LICENSE](LICENSE)）。
