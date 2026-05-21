from __future__ import annotations

import re
import uuid
from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:12]}"


def slugify(value: str) -> str:
    slug = value.strip().lower()
    slug = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", slug)
    slug = re.sub(r"-+", "-", slug).strip("-")
    return (slug or "opc-project")[:80]


class TaskStatus(str, Enum):
    queued = "queued"
    running = "running"
    blocked = "blocked"
    done = "done"
    failed = "failed"
    skipped = "skipped"


class Confidence(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class ProjectCreate(BaseModel):
    project_name: str
    decision: str = ""
    industry: str = ""
    target_market: str = ""
    description: str = ""
    root: str | None = None


class Project(BaseModel):
    id: str = Field(default_factory=lambda: new_id("proj"))
    name: str
    description: str = ""
    industry: str = ""
    target_market: str = ""
    current_decision: str = ""
    stage: str = "workspace_initialized"
    created_at: str = Field(default_factory=now_iso)
    updated_at: str = Field(default_factory=now_iso)


class Workspace(BaseModel):
    id: str = Field(default_factory=lambda: new_id("ws"))
    project_id: str
    root_path: str
    manifest_path: str = "workspace_manifest.yml"
    db_path: str = "db/opc_kb.sqlite"
    status: str = "active"
    created_at: str = Field(default_factory=now_iso)
    updated_at: str = Field(default_factory=now_iso)
    notes: str = ""


class DocumentIn(BaseModel):
    project_id: str
    title: str
    doc_type: str = "internal_note"
    source_name: str = ""
    source_url: str = ""
    summary: str = ""
    reliability_level: str = "medium"
    published_at: str = ""


class Document(DocumentIn):
    id: str = Field(default_factory=lambda: new_id("doc"))
    collected_at: str = Field(default_factory=now_iso)
    status: str = "collected"
    file_path: str = ""
    language: str = "zh-CN"
    content_hash: str = ""


class EvidenceIn(BaseModel):
    project_id: str
    claim: str
    evidence_text: str = ""
    pestel_dimension: str = ""
    total_score: int = 0
    confidence_level: Confidence = Confidence.medium
    strategic_implication: str = ""
    document_id: str = ""
    chunk_id: str = ""


class Evidence(EvidenceIn):
    id: str = Field(default_factory=lambda: new_id("ev"))
    created_at: str = Field(default_factory=now_iso)


class AgentTaskIn(BaseModel):
    project_id: str
    module_id: str
    task_type: str
    task_title: str
    task_payload: str = "{}"
    status: TaskStatus = TaskStatus.queued
    priority: int = 2
    depends_on: str = ""
    assigned_subagent: str = "runtime_selected"


class AgentTask(AgentTaskIn):
    id: str = Field(default_factory=lambda: new_id("task"))
    created_at: str = Field(default_factory=now_iso)
    started_at: str = ""
    finished_at: str = ""
    error_message: str = ""


class ModuleOutputIn(BaseModel):
    project_id: str
    module_id: str
    output_type: str
    output_markdown: str = ""
    output_json: str = "{}"
    confidence_level: Confidence = Confidence.medium
    task_id: str = ""


class ModuleOutput(ModuleOutputIn):
    id: str = Field(default_factory=lambda: new_id("out"))
    created_at: str = Field(default_factory=now_iso)


class OrchestrationRequest(BaseModel):
    project_id: str
    user_goal: str
    available_materials: list[str] = Field(default_factory=list)
    need_workspace: bool = True
    need_dashboard: bool = True
    need_report: bool = False


class OrchestrationPlan(BaseModel):
    project_id: str
    user_goal: str
    modules_to_load: list[str]
    tasks: list[AgentTask]
    missing_information: list[str]
    next_actions: list[str]


class DashboardState(BaseModel):
    meta: dict[str, Any]
    project: dict[str, Any]
    documents: list[dict[str, Any]]
    evidence_items: list[dict[str, Any]]
    agent_tasks: list[dict[str, Any]]
    module_outputs: list[dict[str, Any]]
