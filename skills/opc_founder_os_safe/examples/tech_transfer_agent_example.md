# 示例：高校技术转移 Agent 项目

## 输入

项目名称：AI 技术转移评估智能体

当前决策：是否优先服务高校科研成果转化场景

目标用户：高校科研团队、技术转移办公室、创新创业参赛团队

## 推荐加载模块

- 00_orchestrator
- 01_project_intake
- 04_strategic_intelligence
- 05_scenario_matching
- 07_business_model
- 08_mvp_roadmap
- 10_knowledge_base_manager
- 11_workspace_planner
- 12_dashboard_planner

## 预期输出

1. 项目档案
2. PESTEL 信息缺口矩阵
3. 异步 Subagent 任务板
4. 资料库规划
5. 证据评分规则
6. MVP 路线图
7. 下一步行动建议

## 示例任务板

| Task ID | 模块 | 目标 | 状态 |
|---|---|---|---|
| T1 | 01_project_intake | 建立项目档案 | queued |
| T2 | 04_strategic_intelligence | 规划 PESTEL 检索 | queued |
| T3 | 05_scenario_matching | 排序落地场景 | waiting_evidence |
| T4 | 10_knowledge_base_manager | 规划资料库 | queued |
| T5 | 08_mvp_roadmap | 输出 MVP 路线图 | blocked |
