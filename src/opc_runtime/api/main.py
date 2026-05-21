from __future__ import annotations

from importlib.resources import files
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from opc_runtime.application.kb_service import KBService
from opc_runtime.application.orchestrator import Orchestrator
from opc_runtime.application.workspace_service import WorkspaceService
from opc_runtime.config import get_settings
from opc_runtime.domain.models import (
    AgentTaskIn,
    DocumentIn,
    EvidenceIn,
    ModuleOutputIn,
    OrchestrationRequest,
    ProjectCreate,
)
from opc_runtime.infrastructure.sqlite_repo import SQLiteRepo

settings = get_settings()
app = FastAPI(title="OPC Founder OS Runtime", version="0.1.1")

web_dir = Path(str(files("opc_runtime").joinpath("static")))
if web_dir.exists():
    app.mount("/static", StaticFiles(directory=str(web_dir)), name="static")


def repo_for(project_id: str | None = None) -> SQLiteRepo:
    del project_id
    db = settings.workspace_root / "_runtime" / "db" / "opc_runtime.sqlite"
    return SQLiteRepo(db)


def kb() -> KBService:
    db = settings.workspace_root / "_runtime" / "db" / "opc_runtime.sqlite"
    return KBService(db)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "opc-founder-os-runtime"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    html = web_dir / "dashboard.html"
    if html.exists():
        return html.read_text(encoding="utf-8")
    return "<h1>OPC Founder OS Runtime</h1><p>Dashboard file missing.</p>"


@app.post("/api/workspaces")
def create_workspace(req: ProjectCreate) -> dict:
    root = Path(req.root) if req.root else settings.workspace_root
    svc = WorkspaceService(root, settings.dashboard_source)
    result = svc.create_workspace(req)

    runtime_repo = repo_for()
    runtime_repo.upsert("projects", result["project"])
    runtime_repo.upsert("workspaces", result["workspace"])
    for task in result.get("tasks", []):
        runtime_repo.upsert("agent_tasks", task)
    return result


@app.post("/api/documents")
def add_document(req: DocumentIn) -> dict:
    return kb().add_document(req).model_dump(mode="json")


@app.get("/api/documents")
def list_documents(project_id: str | None = None) -> list[dict]:
    return repo_for().list("documents", project_id)


@app.post("/api/evidence")
def add_evidence(req: EvidenceIn) -> dict:
    return kb().add_evidence(req).model_dump(mode="json")


@app.get("/api/evidence")
def list_evidence(project_id: str | None = None) -> list[dict]:
    return repo_for().list("evidence_items", project_id)


@app.post("/api/tasks")
def add_task(req: AgentTaskIn) -> dict:
    return kb().add_task(req).model_dump(mode="json")


@app.get("/api/tasks")
def list_tasks(project_id: str | None = None) -> list[dict]:
    return repo_for().list("agent_tasks", project_id)


@app.post("/api/tasks/{task_id}/advance")
def advance_task(task_id: str) -> dict:
    task = kb().advance_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="task not found")
    return task


@app.post("/api/module-outputs")
def add_output(req: ModuleOutputIn) -> dict:
    return kb().add_output(req).model_dump(mode="json")


@app.get("/api/module-outputs")
def list_outputs(project_id: str | None = None) -> list[dict]:
    return repo_for().list("module_outputs", project_id)


@app.get("/api/dashboard-state")
def dashboard_state(project_id: str | None = None) -> dict:
    return repo_for().export_dashboard_state(project_id)


@app.post("/api/orchestrate")
def orchestrate(req: OrchestrationRequest) -> dict:
    plan = Orchestrator(settings.skill_root).plan(req)
    for task in plan.tasks:
        repo_for().upsert_model("agent_tasks", task)
    return plan.model_dump(mode="json")
