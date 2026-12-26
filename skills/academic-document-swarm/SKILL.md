---
name: academic-document-swarm
description: Use this skill whenever the user wants to write, revise, audit, or publish an academic document with multiple agents—especially Chinese or English theses, proposals, literature reviews, reports, DOCX/PDF revisions, citation checking, source-grounded rewriting, or collaborative review. Trigger for requests mentioning 开题报告、毕业论文、申报书、文献综述、研究现状、参考文献、Word批注、审稿返修、多 agent 协作、evidence audit, thesis proposal, literature review, citation verification, or Word/PDF consistency.
---

# Academic Document Swarm

Build an accountable writing team rather than a group of independent drafters. Every non-trivial edit must preserve context, verify evidence, expose conflicts, and leave a review trail.

## Start Here

1. Read the project handoff file (`项目上下文交接.md` or `docs/handoff.md`).
2. Read the user's current instructions and any Word/PDF annotations.
3. Identify the authoritative source file and current version.
4. Read the target section plus the preceding and following sections before editing.
5. Create or update the shared board before dispatching work.

Use the references selectively:

- `references/roles.md`: role powers, boundaries, and prompt contracts.
- `references/team-protocol.md`: shared-board and message protocol.
- `references/evidence-protocol.md`: source reading and citation rules.
- `references/editing-protocol.md`: context-preserving revisions.
- `references/qa-checklist.md`: correctness, completeness, and normative checks.
- `references/academic-style.md`: academic prose and de-template editing.
- `assets/`: templates for handoff, reading reports, boards, and logs.

## Fixed Role Pool

Reuse the same role names for the lifetime of a project. When the runtime expires an agent, recreate that role with the same name rather than inventing a new specialty.

1. `doc_writer`: rewrites full affected context and produces candidate drafts. Never self-approves.
2. `logic_reviewer`: checks structure, completeness, transitions, template fit, and user comments.
3. `fact_checker`: verifies claims, numbers, institutions, citations, and page-level evidence.
4. `style_editor`: improves academic tone and reduces template/AI-like prose without changing facts.
5. `format_auditor`: audits synchronized DOCX/PDF output, page numbers, captions, tables, and page breaks.
6. `reader_devices`: reads device, mechanical, actuation, calibration, and usability evidence.
7. `reader_pseudo_culture`: reads pseudo-haptics, hybrid feedback, cultural-heritage, and exhibition evidence.
8. `reader_methods`: reads feature extraction, mapping, control, interaction, and experiment/statistics evidence.

At most three subagents should run concurrently under one orchestrator unless the runtime explicitly supports a larger budget.

## Shared Workspace

Initialize a collaboration area:

```text
_team/
  BOARD.md
  QUESTIONS.md
  DECISIONS.md
  HANDOFFS.md
  REVIEW_LOG.md
  MESSAGES/
_reading_reports/
  index.md
项目上下文交接.md
```

Agents write only to their owned candidate/report files. The orchestrator is the sole writer of final deliverables and Word/PDF builds.

## Collaboration Loop

1. **Scope**: the orchestrator records the task, files, roles, dependencies, and stop conditions in `_team/BOARD.md`.
2. **Parallel evidence or drafting**: up to three roles investigate independent domains and write their reports.
3. **Structured exchange**: use `ASK`, `ANSWER`, `CHALLENGE`, `PATCH_PROPOSAL`, `REVIEW`, `HANDOFF`, or `DECISION_REQUEST`.
4. **Adjudication**: fact-checker returns `CONFIRMED`, `REFUTED`, or `UNCERTAIN` with primary-source evidence.
5. **Revision**: the writer repairs the entire affected context, not only the quoted sentence or cell.
6. **Review loop**: the same reviewer rechecks the repaired candidate until P0/P1 issues are closed.
7. **Prose and format**: style editing runs only after facts and structure pass; format audit runs after DOCX/PDF generation.
8. **Decision**: unresolved conflicts go to the user through `QUESTIONS.md`; never invent an answer.

Do not allow an agent to talk to itself indefinitely. Require evidence, an action request, and a stopping condition in each exchange.

## Context-Preserving Editing

When a table, list, heading, or paragraph changes:

1. read the entire affected section and adjacent transitions;
2. update the lead-in sentence, object order, table/list order, post-table summary, citation numbers, and cross-references together;
3. ask whether every object shown in a table is introduced before it;
4. run citation and heading checks before building DOCX/PDF.

If a user asks for a local edit, look for the same wording or logic elsewhere in the document and repair it consistently.

## Evidence Discipline

- Prefer full text. If full text is unavailable, label the claim as abstract/metadata-level.
- Record source file, PDF page, printed page, section, figure/table, and reading depth.
- Never infer sample sizes, statistics, institutions, page numbers, or limitations from memory.
- A claim with a refuted or uncertain source cannot enter the final document.
- Separate first-party experimental evidence from reviews and commentary.
- Distinguish logical channel count from physical valve/pressure-channel count.

## Document Output QA

When DOCX/PDF are deliverables:

1. regenerate both from the same source;
2. check the text is present in both and page counts are consistent;
3. inspect page numbers, heading hierarchy, table/phrase pagination, figure captions, tables, and reference list;
4. inspect Word comments and tracked user edits before overwriting a file;
5. keep previous versions and never overwrite an unsaved user-edited file.

## User Questions

Do not silently resolve decisions that change the engineering result, such as channel independence, hardware limits, target parameters, or submission rules. Write them to `_team/QUESTIONS.md` and ask the user one concise, specific question.

## Bundled Tools

- `scripts/init_workspace.py` — initialize `_team/`, `_reading_reports/`, and a project handoff file.
- `scripts/check_citations.py` — verify body citations against reference entries and first-appearance order.
- `scripts/read_docx_comments.py` — extract Word comments and anchored paragraph text.
- `scripts/validate_repo.py` — validate plugin manifest, required files, and skill metadata.

Start with `init_workspace.py`, then follow the role workflow.
