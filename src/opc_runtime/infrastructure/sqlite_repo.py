from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from pydantic import BaseModel

SCHEMA = """
CREATE TABLE IF NOT EXISTS projects (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  description TEXT,
  industry TEXT,
  target_market TEXT,
  current_decision TEXT,
  stage TEXT,
  created_at TEXT,
  updated_at TEXT
);
CREATE TABLE IF NOT EXISTS workspaces (
  id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL,
  root_path TEXT NOT NULL,
  manifest_path TEXT,
  db_path TEXT,
  status TEXT,
  created_at TEXT,
  updated_at TEXT,
  notes TEXT
);
CREATE TABLE IF NOT EXISTS documents (
  id TEXT PRIMARY KEY,
  project_id TEXT,
  title TEXT,
  doc_type TEXT,
  file_path TEXT,
  source_url TEXT,
  source_name TEXT,
  language TEXT,
  published_at TEXT,
  collected_at TEXT,
  reliability_level TEXT,
  status TEXT,
  summary TEXT,
  content_hash TEXT
);
CREATE TABLE IF NOT EXISTS evidence_items (
  id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL,
  document_id TEXT,
  chunk_id TEXT,
  claim TEXT NOT NULL,
  evidence_text TEXT,
  pestel_dimension TEXT,
  total_score INTEGER,
  confidence_level TEXT,
  strategic_implication TEXT,
  created_at TEXT
);
CREATE TABLE IF NOT EXISTS agent_tasks (
  id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL,
  module_id TEXT NOT NULL,
  task_type TEXT,
  task_title TEXT,
  task_payload TEXT,
  status TEXT,
  priority INTEGER,
  depends_on TEXT,
  assigned_subagent TEXT,
  created_at TEXT,
  started_at TEXT,
  finished_at TEXT,
  error_message TEXT
);
CREATE TABLE IF NOT EXISTS module_outputs (
  id TEXT PRIMARY KEY,
  project_id TEXT NOT NULL,
  module_id TEXT NOT NULL,
  task_id TEXT,
  output_type TEXT,
  output_json TEXT,
  output_markdown TEXT,
  confidence_level TEXT,
  created_at TEXT
);
"""


class SQLiteRepo:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _init(self) -> None:
        with self._connect() as conn:
            conn.executescript(SCHEMA)
            conn.commit()

    def upsert_model(self, table: str, model: BaseModel) -> None:
        data = model.model_dump(mode="json")
        self.upsert(table, data)

    def upsert(self, table: str, data: dict[str, Any]) -> None:
        with self._connect() as conn:
            cols = [row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()]
            payload = {k: v for k, v in data.items() if k in cols}
            if "id" not in payload:
                raise ValueError("payload must include id")
            names = list(payload.keys())
            sql = f"INSERT OR REPLACE INTO {table} ({', '.join(names)}) VALUES ({', '.join(['?']*len(names))})"
            conn.execute(sql, [payload[k] for k in names])
            conn.commit()

    def list(self, table: str, project_id: str | None = None) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if project_id and "project_id" in [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]:
                rows = conn.execute(f"SELECT * FROM {table} WHERE project_id=?", (project_id,)).fetchall()
            else:
                rows = conn.execute(f"SELECT * FROM {table}").fetchall()
            return [dict(row) for row in rows]

    def get(self, table: str, item_id: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(f"SELECT * FROM {table} WHERE id=?", (item_id,)).fetchone()
            return dict(row) if row else None

    def export_dashboard_state(self, project_id: str | None = None) -> dict[str, Any]:
        projects = self.list("projects")
        project = None
        if project_id:
            project = self.get("projects", project_id)
        project = project or (projects[0] if projects else {})
        pid = project.get("id") if project else project_id
        return {
            "meta": {"schema_version": "1.0.0", "source": "opc_runtime"},
            "project": project,
            "documents": self.list("documents", pid),
            "evidence_items": self.list("evidence_items", pid),
            "agent_tasks": self.list("agent_tasks", pid),
            "module_outputs": self.list("module_outputs", pid),
        }

    def backup_json(self, out_path: Path, project_id: str | None = None) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(self.export_dashboard_state(project_id), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
