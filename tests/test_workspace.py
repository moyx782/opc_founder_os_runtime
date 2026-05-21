from pathlib import Path

from opc_runtime.application.workspace_service import WorkspaceService
from opc_runtime.domain.models import ProjectCreate


def test_create_workspace(tmp_path):
    result = WorkspaceService(tmp_path, Path("apps/web/dashboard.html")).create_workspace(
        ProjectCreate(project_name="AI Tech Transfer Agent", decision="test")
    )
    root = Path(result["workspace"]["root_path"])
    assert root.exists()
    assert (root / "db" / "opc_kb.sqlite").exists()
    assert (root / "workspace_manifest.json").exists()
    assert (root / "data" / "exports" / "dashboard_state.json").exists()
