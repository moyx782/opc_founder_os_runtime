# FAQ

## Q1：这个 Skill 会自动联网吗？

不会。本 Skill 只规划检索能力和来源优先级，不直接执行联网请求。

## Q2：这个 Skill 会自动创建文件吗？

不会。SkillHub 安全版只输出 workspace 规划和人工审核步骤。

## Q3：为什么没有脚本和 HTML？

为了通过 SkillHub 安全审核，当前包移除了可执行脚本、网页脚本、SQL 初始化脚本和外部 JSON Schema。

## Q4：如何实现一键启动？

建议把一键启动器作为单独的本地 runtime 项目维护。SkillHub 负责规划，本地 runtime 负责执行。

## Q5：如果平台不能读取子目录怎么办？

根目录 `SKILL.md` 已经包含主要路由逻辑，可以独立工作。
