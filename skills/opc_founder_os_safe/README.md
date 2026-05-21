# OPC 一人公司 Founder OS 安全版

这是一个面向 **OPC（一人公司 / One-Person Company）**、Solo Founder、技术转移项目和创新创业比赛的模块化 Skill 套件。

本版本为 **SkillHub 安全提交版**，只包含 Markdown 与 YAML 规则文档，不包含可执行脚本、网页脚本、本地监听服务、SQL 初始化脚本或自动网络请求代码。

## 快速开始

你可以这样调用本 Skill：

```text
请使用 OPC Founder OS 安全版，帮我为以下一人公司项目建立分析流程。

项目名称：AI 技术转移评估智能体
目标用户：高校科研团队、技术转移办公室、创新创业参赛团队
当前战略决策：是否优先服务高校科研成果转化场景
已有资料：项目简介、竞品想法、部分政策信息
希望输出：资料库规划、PESTEL 信息缺口、异步任务板、MVP 路线图

请先不要直接生成最终报告，而是先输出：
1. 项目档案
2. 需要加载的子模块
3. 异步任务板
4. 资料库规划
5. 证据评分方式
6. 下一步行动
```

## SkillHub 上传建议

| 字段 | 建议内容 |
|---|---|
| Slug | `opc-founder-os-safe-cn` |
| 显示名称 | `OPC 一人公司 Founder OS 安全版` |
| 描述 | `一个面向 OPC（一人公司）/ Solo Founder 的模块化异步 Founder OS Skills 套件，支持 workspace 规划、资料库沉淀、战略情报检索、证据评分、异步 Subagent 分工、MVP 路线图和报告生成。本版本不包含可执行脚本或本地监听服务。` |
| 版本号 | `1.3.2` |
| 变更说明 | `增强 README 快速开始、FAQ、异常处理策略和完整示例；保持 SkillHub 安全版，仅包含 Markdown 与 YAML 文件。` |

## 文件结构

```text
.
├─ SKILL.md
├─ README.md
├─ suite_manifest.yml
├─ config/
├─ skills/
├─ templates/
├─ knowledge_base/
├─ docs/
└─ examples/
```

## 核心能力

- 项目建档
- 异步任务规划
- Subagent 分工
- PESTEL 战略情报
- 中国国内权威来源优先策略
- 资料库字段规划
- 证据评分
- 应用场景匹配
- 用户画像与 JTBD
- 商业模式验证
- MVP 路线图
- Dashboard 结构规划
- 报告生成

## FAQ

### Q1：这个 Skill 会自动联网吗？

不会。本 Skill 只规划信息源和检索能力，不直接执行联网请求。是否联网取决于当前 Agent Runtime 是否提供检索能力。

### Q2：这个 Skill 会自动创建本地文件吗？

SkillHub 安全版不会直接创建本地文件，只会输出 workspace 结构和初始化计划。本地创建应由用户确认后在本地 Agent Runtime 中执行。

### Q3：为什么不包含脚本和 HTML 文件？

为了通过 SkillHub 安全审核，当前版本移除了可执行脚本、HTML JS、SQL 初始化脚本和外部 JSON Schema。它保留的是安全的能力规划、模块流程和文档模板。

### Q4：如果我想要一键启动怎么办？

建议将本地启动器作为单独的本地 runtime 项目维护，不放入 SkillHub 技能包。SkillHub 版本负责规划，本地 runtime 负责执行。

### Q5：它适合什么项目？

适合 OPC（一人公司）、Solo Founder、创新创业比赛、技术转移评估、MVP 规划、战略情报分析和项目资料库规划。

### Q6：平台不支持子目录动态加载怎么办？

根目录 `SKILL.md` 已经包含核心路由逻辑。即使平台只读取主文件，也可以完成项目建档、任务拆分、资料库规划和报告生成。

## 异常处理策略

如果用户信息不足：

- 先建立 `project_profile` 草稿。
- 明确标注假设。
- 列出 `missing_information`。
- 不直接输出最终结论。

如果缺少资料：

- 先使用已有信息生成最小版本。
- 输出资料收集计划。
- 标注证据不足的判断。

如果环境不支持工具调用：

- 不假装已经完成检索。
- 输出所需能力和人工执行步骤。
- 将任务标记为 `blocked` 或 `waiting_evidence`。

如果证据冲突：

- 分别列出冲突来源。
- 标注冲突原因。
- 不强行给出确定结论。

## 完整示例：高校技术转移 Agent 项目

输入：

```text
项目名称：AI 技术转移评估智能体
当前决策：是否优先服务高校科研成果转化场景
目标用户：高校科研团队、技术转移办公室、创新创业参赛团队
```

期望输出：

1. 项目档案
2. PESTEL 信息缺口矩阵
3. 异步 Subagent 任务板
4. 资料库规划
5. 证据评分规则
6. MVP 路线图
7. 下一步行动建议

推荐加载模块：

- `00_orchestrator`
- `01_project_intake`
- `04_strategic_intelligence`
- `05_scenario_matching`
- `07_business_model`
- `08_mvp_roadmap`
- `10_knowledge_base_manager`
- `11_workspace_planner`
- `12_dashboard_planner`

## 发布建议

这个版本适合先发布到 SkillHub。若后续要实现真实一键启动、网页 Dashboard 或本地数据库写入，建议作为独立本地 runtime 项目维护，不要直接放入 SkillHub 技能包。
