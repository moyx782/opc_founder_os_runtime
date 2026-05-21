from __future__ import annotations

import json
import shutil
from pathlib import Path

from opc_runtime.domain.models import Project, Workspace, now_iso, slugify

DEFAULT_DIRS = [
    "config", "data/raw/uploads", "data/raw/pdf", "data/raw/web", "data/raw/rss", "data/raw/images", "data/raw/notes",
    "data/processed/markdown", "data/processed/chunks", "data/processed/summaries", "data/processed/extractions",
    "data/exports/reports", "data/exports/pitch", "data/exports/tables", "data/exports/assets",
    "db", "indexes/fts", "indexes/vector", "tasks/queued", "tasks/running", "tasks/done", "tasks/failed",
    "reports", "logs", "scratch", "web",
]


class WorkspaceStore:
    def __init__(self, root: Path, dashboard_source: Path | None = None):
        self.root = Path(root)
        self.dashboard_source = Path(dashboard_source) if dashboard_source else None

    def create(self, project: Project) -> Workspace:
        workspace_root = self.root / slugify(project.name)
        for d in DEFAULT_DIRS:
            (workspace_root / d).mkdir(parents=True, exist_ok=True)
        workspace = Workspace(project_id=project.id, root_path=str(workspace_root))
        self._write_create_only(workspace_root / "README.md", f"# {project.name}\n\nOPC Founder OS workspace.\n")
        self._write_create_only(workspace_root / "config" / "project.json", json.dumps(project.model_dump(mode="json"), ensure_ascii=False, indent=2))
        self._write_create_only(workspace_root / "workspace_manifest.json", json.dumps({
            "workspace": workspace.model_dump(mode="json"),
            "project": project.model_dump(mode="json"),
            "folders": DEFAULT_DIRS,
            "created_at": now_iso(),
        }, ensure_ascii=False, indent=2))
        self._write_create_only(workspace_root / "tasks" / "queued" / "initial_tasks.md", "# Initial Tasks\n\n- project_profile_review\n- source_registry_setup\n- evidence_schema_check\n")
        if self.dashboard_source and self.dashboard_source.exists():
            target = workspace_root / "web" / "dashboard.html"
            if not target.exists():
                shutil.copyfile(self.dashboard_source, target)
        return workspace

    def _write_create_only(self, path: Path, content: str) -> None:
        if path.exists():
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
