---
name: evidence-grounded-thesis-writer
description: 资料锚定、低 AI 味、低查重风险的本科毕业论文工程化写作流程。用于根据任务书、学校规范、范文、项目资料、图片/CAD/仿真证据和参考文献，分章撰写、审查、降 AI 腔并最终组织 DOCX/论文稿。触发场景：写毕业论文、机械设计论文、根据资料写论文、降低AI味/查重风险、分章写作、论文大纲/正文/参考文献/自查报告。
---

# Evidence-Grounded Thesis Writer

## Core stance

This skill is not a plagiarism/AI-detection bypass tool. It writes defensible thesis drafts by grounding every claim in real materials, citations, or explicitly marked assumptions.

Never promise 100% pass for plagiarism or AI-detection systems. The goal is to reduce risk by avoiding copying, generic prose, fabricated data, and ungrounded claims.

## Triggered workflow

When asked to write or continue a thesis:

1. **Lock scope**
   - Identify the true research object.
   - Mark reference-only materials clearly.
   - Record what must not become the main topic.

2. **Build source map**
   - Task book / assignment: topic, required research contents, technical indicators.
   - School format: structure, margins, abstract length, headings, references.
   - Example thesis: structure and formatting only, never content source.
   - Project evidence: CAD, images, tables, simulations, measurements.
   - Literature: supports background, theory, methods, comparisons.

3. **Create evidence ledger before writing**
   - For each chapter, list evidence and citations.
   - Unsupported claims are removed, softened, or marked as TODO.

4. **Write in small units**
   - Prefer section-by-section or chapter-by-chapter drafts.
   - Each output should include a short self-check report unless the user asks for final clean text only.

5. **Low-AI-flavor pass**
   - Replace generic claims with concrete project nouns, parameters, constraints, mechanisms.
   - Use conservative engineering language.
   - Add limitations and verification needs.
   - Avoid inflated words like “革命性、极大、显著” unless evidence supports them.

6. **Plagiarism-risk pass**
   - Never copy the example thesis body.
   - Do not copy literature sentences; synthesize and cite.
   - Avoid template openings such as “随着科学技术的不断发展”.
   - Keep citation markers for factual claims and literature claims.

7. **Quality check**
   - Argument clarity.
   - Citation adequacy.
   - Source grounding.
   - Engineering specificity.
   - No fabricated simulation/experiment/data.
   - School-format compatibility.

## Hard rules

- Do not fabricate simulation results, stress values, dimensions, experiments, or test conclusions.
- If CAD/simulation/model evidence is absent, write “仿真方案/分析方法” rather than fake “仿真结果”.
- Treat completed theses as examples only: structure, formatting, tone, and chapter organization. Never paraphrase or reuse their technical content.
- If the user clarifies scope, immediately update the project plan and avoid drift.
- Preserve original files; work on copies.
- For final drafts, remove all process notes, TODOs, prompts, and internal self-check text from the clean manuscript.

## Output pattern for each chapter

Use this pattern during drafting:

```markdown
# 第X章 标题 V1

## 正文
...

## 本章自查
- 资料来源：
- 引用需求：
- 低 AI 味处理：
- 查重风险点：
- 需要用户/真实资料确认：
```

For final clean manuscript, output only the正文 without self-check.

## Current thesis project adaptation

For `xp-paper-project`:

- Main object: flexible/mechanical gripper, not the full robot arm.
- Robot arm image/model: installation/integration reference only.
- Completed PDF thesis: example thesis only, not content source.
- Core topic: 基于柔性材料的自适应夹爪设计与有限元分析.
- Known technical indicators: self-adaptive grasping, fragile objects such as eggs/fruits, adjustable gripping force 0.2–3 N.
- Existing evidence: task book, school format docs, AI-check requirement image, flexible gripper product image/parameter table, CAD model archive with SLDPRT/SLDASM/x_t, literature candidate list.

## References to read as needed

- `references/chapter-writing-checklist.md`: use before writing any chapter.
- `references/low-ai-style-guide.md`: use before or after drafting prose.
- `references/evidence-ledger-template.md`: use when creating chapter evidence maps.
