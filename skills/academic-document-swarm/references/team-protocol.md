# Team Protocol

## Shared blackboard

Maintain these files in a project:

- `_team/BOARD.md` — task id, goal, owner, dependencies, state, deliverable, reviewer.
- `_team/QUESTIONS.md` — questions requiring another agent or the user.
- `_team/DECISIONS.md` — accepted decisions and change conditions.
- `_team/HANDOFFS.md` — what was done, files changed, verified facts, open issues, next action.
- `_team/REVIEW_LOG.md` — review round, P0/P1/P2 counts, status, re-review evidence.
- `_team/MESSAGES/` — one file per cross-role thread.

## Message anatomy

Every message contains:

```text
from:
to:
task_id:
type: ASK | ANSWER | CHALLENGE | PATCH_PROPOSAL | REVIEW | HANDOFF | DECISION_REQUEST
current conclusion:
evidence: files, page/section, citation number
requested action:
blocking level:
reply/reference:
```

File naming:

```text
<task_id>__<from>__<to>__<type>__<sequence>.md
```

## Review loop

1. Writer submits a complete candidate.
2. Fact-checker marks each material claim.
3. Reviewer returns `CHANGES_REQUESTED` with exact locations and reasons.
4. Writer repairs the whole affected context.
5. Fact-checker resolves new evidence.
6. The same reviewer re-reviews.
7. Style editor and format auditor run only after P0/P1 are closed.

Maximum two repair rounds per task. Remaining disputes go to the user.

## Authority

- Evidence overrides preference.
- Fact-checker decides whether evidence supports a claim.
- Reviewer decides whether the document meets requirements.
- Writer owns wording and structural implementation.
- The orchestrator resolves workflow deadlocks and writes final files.
