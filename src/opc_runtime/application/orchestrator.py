from __future__ import annotations

from pathlib import Path

from opc_runtime.domain.models import AgentTask, OrchestrationPlan, OrchestrationRequest
from opc_runtime.infrastructure.skill_loader import SkillLoader


class Orchestrator:
    def __init__(self, skill_root: Path):
        self.loader = SkillLoader(skill_root)

    def plan(self, req: OrchestrationRequest) -> OrchestrationPlan:
        goal = req.user_goal.lower()
        modules = ["00_orchestrator", "01_project_intake"]
        missing: list[str] = []
        if req.need_workspace or "workspace" in goal or "资料库" in goal:
            modules += ["10_knowledge_base_manager", "11_workspace_planner"]
        if "政策" in req.user_goal or "市场" in req.user_goal or "pestel" in goal:
            modules += ["04_strategic_intelligence"]
        if "场景" in req.user_goal or "用户" in req.user_goal:
            modules += ["05_scenario_matching", "06_user_persona"]
        if "商业" in req.user_goal or "mvp" in goal:
            modules += ["07_business_model", "08_mvp_roadmap"]
        if req.need_dashboard or "html" in goal or "网页" in req.user_goal or "dashboard" in goal:
            modules += ["12_dashboard_planner"]
        if req.need_report or "报告" in req.user_goal:
            modules += ["09_report_generator"]
        if not req.available_materials:
            missing.append("缺少原始项目资料，建议上传项目简介、PPT、调研记录或政策材料。")
        modules = list(dict.fromkeys(modules))
        tasks = [
            AgentTask(
                project_id=req.project_id,
                module_id=m,
                task_type="module_run",
                task_title=f"运行模块 {m}",
                priority=i + 1,
                assigned_subagent=f"{m}_subagent",
            )
            for i, m in enumerate(modules)
        ]
        return OrchestrationPlan(
            project_id=req.project_id,
            user_goal=req.user_goal,
            modules_to_load=modules,
            tasks=tasks,
            missing_information=missing,
            next_actions=["先保存任务板", "补齐缺失资料", "对高影响证据做交叉验证", "生成阶段性报告"],
        )
