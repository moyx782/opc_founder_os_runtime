# OPC Founder OS Local Runtime v0.1.1

这是 **OPC（一人公司 / One-Person Company）Founder OS Skill** 的本地全量 Runtime 包。

SkillHub 安全版只保留规划和文档，不包含可执行脚本；本仓库用于 GitHub，本地运行时可以提供完整能力：

- 本地 workspace 初始化
- SQLite 资料库
- 文件资料归档
- 异步任务队列
- Subagent 任务包生成
- 证据评分与 PESTEL 分类
- HTML Dashboard
- SkillHub 安全版 Skill 加载
- API 服务
- CI 自动测试


## 本地验证状态

本仓库包含可重复执行的验证命令：

```bash
ruff check src tests apps scripts
python -m compileall -q src apps scripts tests
pytest -q
python scripts/smoke_test.py
python -m opc_runtime.scripts.init_workspace --project-name "CLI Test Project" --root ./opc-workspaces --decision "test"
```

验证目标：

- API 服务可启动
- `/health` 正常返回
- `/` 正常返回 Dashboard HTML
- workspace 初始化成功
- SQLite 资料库创建成功
- `web/dashboard.html` 创建成功
- 初始异步任务写入成功

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e .[dev]
pytest
python -m opc_runtime.scripts.start_runtime --host 127.0.0.1 --port 8765
```

打开：

```text
http://127.0.0.1:8765
```

## 一键创建 workspace

```bash
python -m opc_runtime.scripts.init_workspace \
  --project-name "AI 技术转移评估智能体" \
  --root ./opc-workspaces \
  --decision "是否优先做高校科研成果转化场景" \
  --industry "AI / 技术转移 / 创新创业服务" \
  --target-market "中国高校与技术转移办公室"
```

## API 示例

```bash
curl -X POST http://127.0.0.1:8765/api/workspaces \
  -H "Content-Type: application/json" \
  -d '{"project_name":"AI 技术转移评估智能体","decision":"是否优先做高校科研成果转化场景","industry":"AI / 技术转移","target_market":"中国高校"}'
```

## 仓库结构

```text
apps/
  api/                FastAPI app entry
  web/                static dashboard
src/opc_runtime/
  domain/             domain models and contracts
  application/        orchestration and use cases
  infrastructure/     SQLite, filesystem, skill loader, feed adapters
  scripts/            local CLI entrypoints
skills/
  opc_founder_os_safe/ SkillHub 安全版 Skill 文档
scripts/              repo-level helper scripts
tests/                pytest tests
.github/workflows/ci.yml
```

## 安全边界

本地 Runtime 可以写文件、初始化 SQLite 和启动 Web 服务，因此不建议上传到 SkillHub。SkillHub 只上传 `skills/opc_founder_os_safe` 的安全文档版；本仓库作为本地运行时和 GitHub 工程维护。
