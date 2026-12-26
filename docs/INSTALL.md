# Installation

## Codex plugin directory

1. Clone or download this repository.
2. Copy the directory so that `plugin.json` is at the plugin root.
3. Enable or reload plugins in the Codex environment that supports plugin directories.
4. Start a new chat and ask for an academic document review; the bundled skill is discovered through `skills/academic-document-swarm/SKILL.md`.

## Plain skill installation

Copy this folder:

```text
skills/academic-document-swarm/
```

into your skills root. Keep `references/`, `assets/`, and `scripts/` beside `SKILL.md`.

## Verification

```bash
python skills/academic-document-swarm/scripts/validate_repo.py .
```

Expected result:

```text
PASS
```
