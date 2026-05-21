from __future__ import annotations

from importlib.resources import files
from pathlib import Path

from pydantic import BaseModel, Field


def default_dashboard_source() -> Path:
    return Path(str(files("opc_runtime").joinpath("static", "dashboard.html")))


class RuntimeSettings(BaseModel):
    workspace_root: Path = Field(default_factory=lambda: Path("./opc-workspaces"))
    skill_root: Path = Field(default_factory=lambda: Path("./skills/opc_founder_os_safe"))
    dashboard_source: Path = Field(default_factory=default_dashboard_source)
    create_only: bool = True


def get_settings() -> RuntimeSettings:
    return RuntimeSettings()
