# Suggested Skill Dependencies

本 Runtime 允许把其他 Skill 作为能力依赖，但不要在核心代码中硬绑定。建议以文档方式记录下载链接和用途。

## 推荐来源

- SkillHub 中文 Skills 社区：https://skillhub.cn/
- SkillHub Desktop GitHub：https://github.com/skillhub-club/skillhub-desktop
- SkillHub Find Skills：https://skillhub.cn/skills/find-skills
- Claude Code Skills docs：https://code.claude.com/docs/ja/skills

## 建议补充的依赖 Skill 类型

| 类型 | 用途 | 接入方式 |
|---|---|---|
| PDF/OCR Skill | 解析论文、报告、扫描件 | 作为 document_understanding capability |
| RSS/Feed Skill | 国内权威信息源监控 | 作为 authoritative_feed_monitoring capability |
| Zotero/文献 Skill | 管理论文和引用 | 作为 private_knowledge_retrieval capability |
| Browser/网页 Skill | 人工确认网页来源 | 作为 official_source_lookup capability |
| Report Writer Skill | 最终报告生成 | 作为 structured_generation capability |
| Security Review Skill | 检查输出安全和合规 | 作为 evidence_assessment capability |

## 规则

1. 依赖 Skill 只以能力接入，不写死工具名。
2. 所有外部 Skill 的输出都要进入 evidence log 或 module output。
3. 高影响结论必须回到原始来源验证。
