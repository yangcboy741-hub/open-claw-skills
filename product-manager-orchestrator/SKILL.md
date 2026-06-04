---
name: product-manager-orchestrator
description: Legacy alias for dispatch-skill when the current agent is acting as 产品经理/产品负责人 on complex product, research, planning, analysis, or execution tasks. Prefer dispatch-skill. Executor/sub-agent agents must not use this to avoid concrete deliverables.
---

# Legacy Alias

This skill is now an alias of **dispatch-skill（派遣 Skill）**.

产品经理作为总控时使用派遣规则：

```text
收需求 → 确认目标 → 拆任务 → 派子智能体 → 监督进度 → 验收结果 → 汇总汇报
```

被派遣的执行智能体不能用它偷懒。