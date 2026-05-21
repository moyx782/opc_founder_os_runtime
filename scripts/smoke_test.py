import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "src"))

    from fastapi.testclient import TestClient

    from opc_runtime.api.main import app
    from opc_runtime.application.workspace_service import WorkspaceService
    from opc_runtime.domain.models import ProjectCreate

    client = TestClient(app)
    assert client.get("/health").json()["status"] == "ok"
    with TemporaryDirectory() as td:
        result = WorkspaceService(Path(td), ROOT / "apps" / "web" / "dashboard.html").create_workspace(
            ProjectCreate(project_name="Smoke Test Project", decision="test decision")
        )
        workspace_root = Path(result["workspace"]["root_path"])
        assert workspace_root.exists()
        assert (workspace_root / "db" / "opc_kb.sqlite").exists()
        assert (workspace_root / "web" / "dashboard.html").exists()
        assert (workspace_root / "data" / "exports" / "dashboard_state.json").exists()
    print("smoke ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
