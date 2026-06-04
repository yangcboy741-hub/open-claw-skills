# dispatch-visible

## Description
Use when dispatching sub-agents / 子智能体 / 派遣 / 派活. Ensures the user can see which numbered agent is doing what.

## Rules
1. After spawning a sub-agent, immediately report a visible dispatch line:
   `已派遣：<编号>号智能体｜任务：<任务名>｜预计：<时间>｜标识：<label/session key>`
2. If multiple agents are spawned, number them 1号, 2号, 3号 and keep the mapping stable.
3. Tell the user what result each agent is expected to return.
4. If the user asks for an answer before completion, answer with confirmed information and state which numbered agent is still running.
5. Do not hide dispatch identifiers when they are useful for user oversight.
