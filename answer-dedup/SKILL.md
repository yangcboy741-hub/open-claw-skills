# answer-dedup

## Description
Use before replying after sub-agent results, timeouts, or repeated user prompts. Prevents duplicate answers and turns raw results into a clean final answer.

## Workflow
1. Review what has already been said in this turn/thread.
2. Extract only new information from sub-agent results.
3. Merge initial answer + new result into one clean response when appropriate.
4. Mark facts as:
   - 已确认
   - 未确认
   - 需继续查证
5. If a sub-agent timed out or failed, state the failure briefly and propose the smallest next executable step with an estimate.
6. Never forward raw internal metadata, session stats, or tool output directly.
7. Do not repeat old content unless the user explicitly asks for a full recap.
## 完成汇报

- 派遣任务完成后，必须向老板做汇报，而不是静默结束。
- 工作完成后，必须输出完成汇报，包含：
  1. 完成了什么
  2. 哪个智能体/工具完成的
  3. 产出在哪里或结果是什么
  4. 是否还有未完成/失败/需确认事项
  5. 下一步建议（如有）
- 如果只是阶段性完成，要明确写“阶段性完成”，不要让老板误以为全部完成。
- 汇报要合并去重，避免重复旧内容。
