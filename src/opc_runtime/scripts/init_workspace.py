from __future__ import annotations

import argparse
from pathlib import Path

from opc_runtime.application.workspace_service import WorkspaceService
from opc_runtime.config import get_settings
from opc_runtime.domain.models import ProjectCreate


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize an OPC Founder OS workspace")
    parser.add_argument("--project-name", required=True)
    parser.add_argument("--root", default="./opc-workspaces")
    parser.add_argument("--decision", default="")
    parser.add_argument("--industry", default="")
    parser.add_argument("--target-market", default="")
    parser.add_argument("--description", default="")
    args = parser.parse_args()
    req = ProjectCreate(
        project_name=args.project_name,
        root=args.root,
        decision=args.decision,
        industry=args.industry,
        target_market=args.target_market,
        description=args.description,
    )
    settings = get_settings()
    result = WorkspaceService(Path(args.root), settings.dashboard_source).create_workspace(req)
    workspace_root = Path(result["workspace"]["root_path"])
    print("OPC workspace initialized")
    print(f"workspace_path={workspace_root}")
    print(f"project_id={result['project']['id']}")
    print(f"db_path={workspace_root / result['workspace']['db_path']}")
    print(f"dashboard_path={workspace_root / 'web' / 'dashboard.html'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
