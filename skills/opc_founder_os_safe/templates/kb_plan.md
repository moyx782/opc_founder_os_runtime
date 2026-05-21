# 资料库规划模板

## 资料链路

Document → Chunk → Evidence → Insight → Decision → Action

## 数据对象

| 对象 | 用途 | 关键字段 |
|---|---|---|
| projects | 保存项目档案 | name, decision, industry, stage |
| documents | 保存资料记录 | title, source, type, summary |
| evidence_items | 保存证据 | claim, score, implication |
| agent_tasks | 保存任务 | module, status, dependency |
| module_outputs | 保存模块输出 | module_id, output_type, confidence |
