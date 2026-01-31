# [PROJECT_NAME] Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### [PRINCIPLE_1_NAME]
<!-- Example: I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### [PRINCIPLE_3_NAME]
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
[PRINCIPLE_3_DESCRIPTION]
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### [PRINCIPLE_4_NAME]
<!-- Example: IV. Integration Testing -->
[PRINCIPLE_4_DESCRIPTION]
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### [PRINCIPLE_5_NAME]
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
[PRINCIPLE_5_DESCRIPTION]
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

## [SECTION_2_NAME]
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->

[SECTION_2_CONTENT]
<!-- Example: Technology stack requirements, compliance standards, deployment policies, etc. -->

## [SECTION_3_NAME]
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->

[SECTION_3_CONTENT]
<!-- Example: Code review requirements, testing gates, deployment approval process, etc. -->

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

[GOVERNANCE_RULES]
<!--
Sync Impact Report

- Version change: unspecified -> 1.0.0
- Modified principles:
	- [PRINCIPLE_1_NAME] -> 基本原则
	- [PRINCIPLE_2_NAME] -> 架构与设计
	- [PRINCIPLE_3_NAME] -> 工程实践
	- [PRINCIPLE_4_NAME] -> 代码质量
	- [PRINCIPLE_5_NAME] -> 环境与依赖
- Added sections:
	- 许可合规与冲突处理
- Removed sections: none
- Templates requiring review:
	- ⚠ .specify/templates/plan-template.md
	- ⚠ .specify/templates/spec-template.md
	- ⚠ .specify/templates/tasks-template.md
	- ⚠ .specify/templates/checklist-template.md
	- ⚠ .specify/templates/agent-file-template.md
- Follow-up TODOs:
	- TODO(RATIFICATION_DATE): original adoption date unknown — please supply an ISO date (YYYY-MM-DD).
-->

```markdown
# AI_Gomoku Constitution

## Core Principles

### 基本原则
- 语言优先：本项目面向中国大陆用户，文档、注释、界面及推理过程优先使用简体中文（中文为首选语言，非中文输出需标注）。
- 设计哲学：保持简洁、实用、易于理解；任何设计决策应以最小复杂度满足需求为目标。
- 文件规范：所有文本文件使用 UTF-8 编码并使用 LF 换行符；代码遵循项目约定的格式化工具。

### 架构与设计
- 遵循 SOLID 原则并采用模块化设计；模块应有清晰接口与文档，便于独立测试与重用。
- 优先采用常见且成熟的设计模式，避免过度设计；新方案须有明确理由并经评审批准。
- 架构约束：在非全新项目中，禁止变更既有目录结构与公共接口，除非通过变更提案并获批准。

### 工程实践
- 遵循开源社区和现代软件工程标准流程；关键流程（CI、代码审查、发布）应自动化。
- 跨平台一致性：工具与脚本需兼顾 Windows / Linux / macOS，保证开发体验一致。
- 最小修改原则：修复缺陷或新增功能时，仅修改必要模块，避免影响无关代码；重大重构需拆分为可回退的变更。

### 代码质量
- 注释与文档：公共 API 必须有清晰说明与示例，复杂实现需内联注释以支持审阅与维护。
- 复杂度控制：通过代码审查与自动化静态分析控制圈复杂度，避免难以测试的实现。
- 可测试性与性能：代码必须易于单元与集成测试；性能要求在相关规范中明确並作为验收条件。

### 环境与依赖
- 环境隔离：开发与运行环境应自动化配置，影响范围限于项目工作区（例如使用项目级 `.env`、容器或虚拟环境），不得污染宿主全局环境。
- 镜像源：为提高可用性与下载速度，优先使用国内镜像（例如阿里云镜像 https://developer.aliyun.com/mirror/）。
- 新增依赖：引入第三方依赖前必须进行安全与许可证评估，并经人工审批记录在变更说明中。

## 许可合规与冲突处理
- 许可合规：第三方依赖须为开源且商业友好，优先选择 MIT 或 Apache-2.0 许可；采用其他许可前须经法律/维护者审批并记录风险。
- 冲突处理：当本宪章与现有项目配置发生冲突时，以现有项目配置为准，除非通过正式变更流程修改项目配置使其遵从本宪章。

## Governance
- Amendments: 宪章的任何变更必须以 Pull Request 形式提出，说明变更理由、影响范围与迁移计划；至少一名维护者（maintainer）批准方可合并。
- Compliance: 所有变更 PR 必须包含“宪章合规检查表”，CI 在合并前应验证关键项（语言、许可、依赖审批、环境隔离）是否已处理。
- Versioning policy:
	- MAJOR: 不兼容的治理或原则删除/重定义时增大 MAJOR（破坏性变更）。
	- MINOR: 新增原则或显著扩展指导性条款时增大 MINOR（向后兼容）。
	- PATCH: 文字修正、明确化或非语义性改进时增大 PATCH。
- Amendment approval: 变更需在 PR 中列明预期版本 bump（MAJOR/MINOR/PATCH）与理由，审阅者应确认版本选择是否合理。
- Review cadence: 定期（至少每 12 个月）进行宪章合规性回顾，必要时启动修订流程。

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): original adoption date unknown — please supply YYYY-MM-DD | **Last Amended**: 2026-01-31

```
