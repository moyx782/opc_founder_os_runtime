from __future__ import annotations

from pathlib import Path

import yaml


class SkillLoader:
    def __init__(self, skill_root: Path):
        self.skill_root = Path(skill_root)

    def load_manifest(self) -> dict:
        path = self.skill_root / "suite_manifest.yml"
        if not path.exists():
            return {"modules": []}
        return yaml.safe_load(path.read_text(encoding="utf-8")) or {"modules": []}

    def list_modules(self) -> list[dict]:
        return list(self.load_manifest().get("modules", []))

    def read_module(self, module_id: str) -> str:
        for module in self.list_modules():
            if module.get("id") == module_id:
                p = self.skill_root / module.get("path", "")
                return p.read_text(encoding="utf-8") if p.exists() else ""
        return ""
