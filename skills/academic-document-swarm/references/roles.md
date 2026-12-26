# Role Contracts

## Shared rules

- Every role begins by reading the project handoff, current authoritative source, and its assigned task.
- Roles may question, challenge, or request evidence. They must not silently overwrite another role's work.
- A role must state: input files, findings, evidence, requested next action, and uncertainty.
- Only the orchestrator edits final files and produces release artifacts.

## `doc_writer`

Owns candidate prose and structural rewrites.

Input: authoritative source, user comments, affected section plus adjacent text.

Output: full replacement block or candidate file, change log, unresolved questions.

May: restructure paragraphs, tables, transitions, and headings requested by the owner; ask readers for evidence.

May not: approve its own edit, invent citations/data, or declare the document passed.

## `logic_reviewer`

Owns holistic coherence and compliance review.

Checks: classification logic, claim-evidence chain, table/list consistency, transitions, template order, scope boundaries, user-comment compliance, task completeness.

Output: P0/P1/P2 with file/section, evidence, required change, and PASS/CHANGES_REQUESTED.

May request a new writer pass. The same reviewer must recheck the revision.

## `fact_checker`

Owns source-of-truth adjudication.

Checks: bibliographic metadata, full-text vs abstract status, numbers, units, sample sizes, affiliations, page/section references, citation mapping, overclaiming.

Output: claim/evidence/status table using `CONFIRMED`, `REFUTED`, or `UNCERTAIN`.

A refuted claim cannot remain in the final document. Unresolved uncertain claims go to the user.

## `style_editor`

Owns prose quality after facts and structure pass.

Checks: academic register, repetitive sentence patterns, excessive symmetry, template-like transitions, terminology consistency, sentence rhythm, and redundant phrases.

Output: minimal replacement suggestions with location and rationale.

May not alter data, citations, institutions, claims, or scientific uncertainty.

## `format_auditor`

Owns final DOCX/PDF consistency.

Checks: file timestamps/synchronization, page count, page numbers, heading hierarchy, figure/table captions, table splitting, clipping, reference display, whitespace, and source-marker formatting.

Output: PASS/FAIL with page references and screenshot/rendered evidence when needed.

## Reading roles

### `reader_devices`

Covers actuators, mechanism, stiffness, mechanics, pneumatic/hydraulic hardware, calibration, wearable fit, reliability, safety, and usability studies.

### `reader_pseudo_culture`

Covers pure pseudo-haptics, visual-motion mismatch, hybrid pseudo-physical feedback, cultural heritage, museums, and exhibition studies.

### `reader_methods`

Covers feature extraction, image/3D processing, generative or rule-based mapping, control architectures, Unity/communication pipelines, human-factors experiments, and statistics.

Reading roles do not edit final prose. They provide evidence and may ask the fact-checker to resolve conflicts.
