# Justin Alibaba Skills

Alibaba.com 国际站运营与内容研究相关 Skill 集合，当前核心 Skill 为 Alibaba.com Keyword Intelligence V3.1.0。

## Skills

### Alibaba.com Keyword Intelligence V3.1.0

轮毂行业市场情报与关键词研究系统，包含车型、竞品和普通关键词三种模式，建立可追溯的车型—竞品—参数—关键词知识库。

- Skill 主入口：[skills/keyword-intelligence/SKILL.md](skills/keyword-intelligence/SKILL.md)
- API 执行引擎：[execution/keyword-intelligence-runner/README.md](execution/keyword-intelligence-runner/README.md)
- GitHub Actions 工作流：[.github/workflows/keyword-intelligence.yml](.github/workflows/keyword-intelligence.yml)
- 车型研究规范：[vehicle-research.md](skills/keyword-intelligence/references/vehicle-research.md)
- 竞品研究规范：[competitor-research.md](skills/keyword-intelligence/references/competitor-research.md)
- API 接入规范：[api-integration.md](skills/keyword-intelligence/references/api-integration.md)
- 数据质量规则：[data-quality-rules.md](skills/keyword-intelligence/references/data-quality-rules.md)
- 评分模型：[keyword-scoring.md](skills/keyword-intelligence/references/keyword-scoring.md)
- 输出 Schema：[research-output.schema.json](skills/keyword-intelligence/schemas/research-output.schema.json)、[keyword.schema.json](skills/keyword-intelligence/schemas/keyword.schema.json)

## 执行方式

1. 在 GitHub 仓库 Actions 中运行 Keyword Intelligence Research。
2. 在仓库 Settings → Secrets and variables → Actions 配置 Google、Jina、Apify 凭据。
3. 下载 workflow artifact，交由 Skill 完成研究分析、证据验证和最终报告生成。

## 安全说明

API 凭据只通过 GitHub Actions Secrets 注入运行环境。禁止提交到 Git、Skill 文档、样例数据、任务输入文件、日志或研究导出文件。采集器与研究 Skill 职责分离：采集器只报告真实 API 调用状态，不伪造搜索量或研究结论。

## License

Apache License 2.0（见 [LICENSE](LICENSE)）。
