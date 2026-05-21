from fastapi.testclient import TestClient

from opc_runtime.api.main import app


def test_health():
    client = TestClient(app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_index_serves_dashboard():
    client = TestClient(app)
    res = client.get("/")
    assert res.status_code == 200
    assert "OPC Founder OS Dashboard" in res.text


def test_create_workspace_mirrors_initial_tasks(tmp_path):
    client = TestClient(app)
    res = client.post(
        "/api/workspaces",
        json={
            "project_name": "API Workspace Test",
            "root": str(tmp_path),
            "decision": "test decision",
            "industry": "AI",
            "target_market": "China",
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["project"]["name"] == "API Workspace Test"
    assert len(data["tasks"]) >= 4


def test_orchestrate():
    client = TestClient(app)
    res = client.post(
        "/api/orchestrate",
        json={
            "project_id": "proj_test",
            "user_goal": "需要 workspace、PESTEL、HTML dashboard 和 MVP 规划",
            "available_materials": [],
            "need_workspace": True,
            "need_dashboard": True,
            "need_report": True,
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert "04_strategic_intelligence" in data["modules_to_load"]
    assert "12_dashboard_planner" in data["modules_to_load"]
