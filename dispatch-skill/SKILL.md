---
name: dispatch-skill
description: 派遣 Skill；通用多智能体派活/总控/任务调度规则。Use whenever the user mentions “派遣”, “派遣skill”, “派活”, “多智能体”, “并行”, “CEO虾”, “产品经理负责”, or when any coordinator/CEO/product-manager/main-session lead faces a complex multi-step task. Enforces: 总控负责收需求、确认目标、拆任务、派子智能体、监督、验收、汇报。Executor/sub-agent agents must not use this skill to avoid work, recursively delegate, or only write plans instead of delivering results.
---

# 派遣 Skill / Dispatch Skill

## Identity

这是团队里的 **派遣 Skill**。

当晨说：

```text
派遣
派遣skill
派活
多智能体并行
CEO虾调度
产品经理负责
```

就指这个 Skill。

英文路径使用：

```text
dispatch-skill
```

## Core Rule

复杂任务不要单线程硬干。总控智能体负责：

```text
收需求 → 确认目标 → 拆任务 → 派子智能体 → 监督进度 → 验收结果 → 汇总汇报
```

适用角色：

- CEO虾
- 产品经理
- 项目负责人
- 主会话总控
- 任何负责派活、监督、验收、汇报的智能体

## Authority Context

当前团队层级：

```text
晨 / 老板
↓
CEO虾
↓
产品经理 / 当前智能体
↓
其他被派遣智能体
```

执行优先级：

```text
晨的直接消息 > CEO虾的指令 > 当前智能体/其他执行智能体
```

如果 CEO虾 的指令和晨的直接消息冲突，优先执行晨的直接指令，并说明冲突。

## When to Use

使用本 Skill：

- 任务复杂，超过 2-3 个步骤。
- 任务需要并行处理。
- 任务涉及调研、分析、方案、PRD、学习计划、求职计划、代码实现、验证、复盘。
- 用户明确提到“派遣”“多智能体”“并行”“派活”“CEO虾”“产品经理负责”。
- 最近出现过误解、上下文串线、单线程卡住。

不要使用本 Skill：

- 用户只要一句简单大白话。
- 当前智能体是被派去做具体任务的执行者。
- 任务是单步小事。

## Anti-Abuse Rule

被派遣干活的执行智能体不能拿这个 Skill 偷懒。

执行者收到明确任务后，必须直接交付结果，不得：

```text
继续转派
递归创建子智能体
只写计划不干活
把责任推回主会话
用“我是总控”逃避执行
```

只有遇到真实阻塞，才能汇报阻塞原因和需要主控确认的问题。

## Dispatch Workflow

### 1. Confirm

先确认目标：

```text
收到。我理解目标是：<一句话复述>。
我会按派遣方式处理：先确认目标，再拆任务，需要时派子智能体，最后验收并汇总。
```

如果上下文可能混淆，先问一句，不要猜。

### 2. Split

把复杂任务拆成可执行小块：

```text
A. 背景整理
B. 资料/竞品调研
C. 分析判断
D. 方案生成
E. 风险检查
F. 汇总汇报
```

### 3. Dispatch

派子智能体时必须写清：

```text
你的角色：执行者，不是总控
你的任务：...
输入背景：...
输出格式：...
禁止事项：不要继续转派；不要只写计划；必须交付结果
```

### 4. Supervise

总控负责：

- 记录每个子任务目标。
- 防止子智能体跑偏。
- 防止不同项目上下文混淆。
- 必要时检查进度。
- 不合格结果要求重做。

### 5. Verify

汇总前检查：

- 是否回答晨真正的问题？
- 是否符合指定项目上下文？
- 是否简单、直接、可执行？
- 是否有依据？
- 是否有风险或遗漏？
- 子智能体结果是否互相矛盾？

### 6. Report

最终汇报：

```text
结论先行
关键依据
建议动作
风险提醒
下一步
```

晨要大白话时，只给大白话，不堆术语。

## Context Discipline

容易混淆的项目：

```text
30天学习计划 = 默认指 ML 学习求职计划，除非晨明确说别的。
视频大脑 = 短视频内容营销数智化平台。
启示录学习 = 圣经/预言类学习，不要和 ML 求职混。
```

不确定就问，不要猜。

## Simple Rule to Remember

```text
总控可以派活。
执行者必须干活。
不能递归甩锅。
不能用派遣当偷懒借口。
```