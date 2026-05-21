from __future__ import annotations

from pathlib import Path

from opc_runtime.domain.models import AgentTask, Project, ProjectCreate
from opc_runtime.infrastructure.file_store import WorkspaceStore
from opc_runtime.infrastructure.sqlite_repo import SQLiteRepo


class WorkspaceService:
    def __init__(self, root: Path, dashboard_source: Path | None = None):
        self.store = WorkspaceStore(root, dashboard_source)

    def create_workspace(self, req: ProjectCreate) -> dict:
        project = Project(
            name=req.project_name,
            description=req.description,
            industry=req.industry,
            target_market=req.target_market,
            current_decision=req.decision,
        )
        ws = self.store.create(project)
        repo = SQLiteRepo(Path(ws.root_path) / ws.db_path)
        repo.upsert_model("projects", project)
        repo.upsert_model("workspaces", ws)
        tasks = self.initial_tasks(project.id)
        for t in tasks:
            repo.upsert_model("agent_tasks", t)
        repo.backup_json(Path(ws.root_path) / "data" / "exports" / "dashboard_state.json", project.id)
        return {
            "project": project.model_dump(mode="json"),
            "workspace": ws.model_dump(mode="json"),
            "tasks": [t.model_dump(mode="json") for t in tasks],
        }

    def initial_tasks(self, project_id: str) -> list[AgentTask]:
        return [
            AgentTask(project_id=project_id, module_id="01_project_intake", task_type="project_profile_review", task_title="补齐项目档案", priority=1),
            AgentTask(project_id=project_id, module_id="04_strategic_intelligence", task_type="pestel_source_plan", task_title="制定中国权威来源检索计划", priority=2),
            AgentTask(project_id=project_id, module_id="10_knowledge_base_manager", task_type="kb_plan", task_title="建立资料库沉淀规则", priority=2),
            AgentTask(project_id=project_id, module_id="12_dashboard_planner", task_type="dashboard_plan", task_title="生成 HTML Dashboard 维护规划", priority=3),
        ]
