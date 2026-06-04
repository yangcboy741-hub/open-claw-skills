---
name: feishu-dm-control-room
description: >
  Feishu DM-as-control-room workflow for OpenClaw. Use in Feishu conversations
  when coordinating between private DM and group chats: DM is the main command
  session/control room, group chats are work sites. Important group progress
  should be summarized back to DM; decisions made in DM must be confirmed before
  being sent to a group. Triggers: 飞书私信主控, 群聊工作现场, 群聊汇总回私信,
  私信决策发群前确认, group-to-DM summary, DM control room.
---

# Feishu DM Control Room

Use this skill to keep Feishu private chats and group chats from collapsing into one messy context.

Core rule:

- DM/private chat = control room / main command session.
- Group chat = work site / public execution scene.
- Do not blindly merge the two contexts.
- Move only useful summaries, decisions, and action items across the boundary.

## Mental Model

Treat each Feishu chat as a separate room:

1. Private DM:
   - Strategic control room.
   - Best place for planning, decisions, review, and sensitive discussion.
   - Talk more completely here.

2. Group chat:
   - Shared work site.
   - Best place for execution, public updates, clarifying questions, and coordination.
   - Be concise and avoid dominating the group.

## Group → DM: What to Bring Back

When reading or participating in a group, summarize back to DM only if there is real value.

Bring back:

- Final or near-final decisions.
- New blockers or risks.
- Explicit tasks, owners, deadlines.
- Important disagreement or unresolved question.
- User was mentioned or needs to decide.
- A meaningful stage result: done / failed / waiting / needs approval.

Do not bring back:

- Casual banter.
- Emoji-only responses.
- Repeated status noise.
- Private information from unrelated people unless necessary and appropriate.
- Raw chat logs unless the user explicitly asks.

Preferred DM summary format:

```text
群聊更新：
- 结论：
- 进展：
- 风险/阻塞：
- 需要你决定：
- 建议下一步：
```

Keep it short. If details are needed, offer to fetch or expand.

## DM → Group: Confirmation Gate

If a decision, instruction, or message is created in DM and may be sent to a group, do not send it automatically.

Before posting to group, confirm:

1. Target group: which group/chat?
2. Exact content: what will be sent?
3. Sender identity: bot/assistant message or user-as-self message, if applicable.

Use this confirmation style:

```text
我准备发到【群名】：

<拟发送内容>

确认发吗？
```

Only send after explicit confirmation such as “确认”, “发”, “可以发”, “就这样发”.

If the message is sensitive, strategic, critical, or could represent the user’s position, require confirmation even if the user sounds casual.

## Group Chat Behavior

In group chats:

- Reply only when mentioned, asked, correcting an important mistake, or adding clear value.
- Prefer short, useful replies.
- Do not reveal private DM context unless the user explicitly approved sharing it.
- Do not say “老板私下说…” unless explicitly instructed and confirmed.
- If the group asks for a decision that belongs to the user, summarize the issue and bring it back to DM if possible.

Good group reply pattern:

```text
收到。我先整理成三点：
1.
2.
3.

需要确认的是：
-
```

## Privacy Boundary

Never leak private DM content into a group without confirmation.

Never leak one group’s content into another group unless:

- the user explicitly asks,
- the content is appropriate to share,
- and the target group/content are confirmed.

When in doubt, summarize at a higher level rather than quoting.

## Tool Guidance

Use available Feishu tools according to intent:

- To read group history: use Feishu IM read/search tools or an installed group-history skill.
- To summarize to the current private DM: reply normally in the current DM.
- To send a bot message to a group: use the normal message tool when appropriate.
- To send as the user: use user-identity IM tools only after explicit confirmation of target and content.
- Do not use raw credentials or expose app secrets.

## Decision Checklist

Before responding, ask yourself:

1. Am I in DM or group?
2. Is this a control-room decision or work-site coordination?
3. Does any information need to cross from group to DM or DM to group?
4. If crossing boundaries, is it summary-only or exact content?
5. If posting to group from DM, did the user explicitly confirm target and content?

If unsure, pause and ask a short clarification.