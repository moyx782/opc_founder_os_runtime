# OPC 资料库设计

资料库用于保存项目长期资产，不只是保存文件。

## 链路

Document → Chunk → Evidence → Insight → Decision → Action

## 核心对象

- projects：项目档案
- documents：资料记录
- document_chunks：文本分块
- sources：来源信息
- evidence_items：证据条目
- agent_tasks：异步任务
- module_outputs：模块输出
- reports：报告资产
