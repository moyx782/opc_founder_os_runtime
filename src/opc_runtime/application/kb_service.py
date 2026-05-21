from __future__ import annotations

from pathlib import Path

from opc_runtime.domain.models import (
    AgentTask,
    AgentTaskIn,
    Document,
    DocumentIn,
    Evidence,
    EvidenceIn,
    ModuleOutput,
    ModuleOutputIn,
    TaskStatus,
    now_iso,
)
from opc_runtime.infrastructure.sqlite_repo import SQLiteRepo


class KBService:
    def __init__(self, db_path: Path):
        self.repo = SQLiteRepo(db_path)

    def add_document(self, item: DocumentIn) -> Document:
        doc = Document(**item.model_dump())
        self.repo.upsert_model("documents", doc)
        return doc

    def add_evidence(self, item: EvidenceIn) -> Evidence:
        ev = Evidence(**item.model_dump())
        self.repo.upsert_model("evidence_items", ev)
        return ev

    def add_task(self, item: AgentTaskIn) -> AgentTask:
        task = AgentTask(**item.model_dump())
        self.repo.upsert_model("agent_tasks", task)
        return task

    def add_output(self, item: ModuleOutputIn) -> ModuleOutput:
        out = ModuleOutput(**item.model_dump())
        self.repo.upsert_model("module_outputs", out)
        return out

    def advance_task(self, task_id: str) -> dict | None:
        task = self.repo.get("agent_tasks", task_id)
        if not task:
            return None
        flow = [TaskStatus.queued.value, TaskStatus.running.value, TaskStatus.blocked.value, TaskStatus.done.value]
        status = task.get("status") or TaskStatus.queued.value
        idx = flow.index(status) if status in flow else 0
        task["status"] = flow[(idx + 1) % len(flow)]
        if task["status"] == TaskStatus.running.value:
            task["started_at"] = now_iso()
        if task["status"] == TaskStatus.done.value:
            task["finished_at"] = now_iso()
        self.repo.upsert("agent_tasks", task)
        return task

    def state(self, project_id: str | None = None) -> dict:
        return self.repo.export_dashboard_state(project_id)
