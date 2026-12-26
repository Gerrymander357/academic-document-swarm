# Evidence Protocol

## Reading depth

Label every source as one of:

- `full-text`: the text body, methods, results, tables/figures were checked;
- `abstract-metadata`: only the formal abstract, indexed metadata, or publisher record was available;
- `inaccessible`: no reliable source was accessible.

Never convert abstract-level evidence into claims about detailed methods, participant counts, or limitations.

## Per-paper record

For each paper record:

- complete bibliographic entry;
- DOI/URL and publisher;
- research problem;
- device, method, dataset, material, or algorithm;
- participants/samples and inclusion criteria;
- comparison/baseline, controls, sequence, and sample size;
- metrics, statistics, and uncertainty;
- key quantitative results with page and figure/table;
- limitations reported by the authors;
- relationship to the user's project;
- one defensible sentence suitable for a literature review;
- reading depth and unresolved questions.

## Citation safety

- Verify citation ↔ claim mapping; a nearby citation is not sufficient.
- Do not reuse a number from a summary when the original task, population, or tool differs.
- Record whether a paper is first-party experimental work, a review, or commentary.
- Use the exact institutional affiliations from title pages/footnotes.
- Do not imply that a result transfers across instruments, modalities, or materials.
- When evidence is missing or contradictory, write `UNCERTAIN` and ask the user.

## Evidence table

```markdown
| Claim | Source | Location | Status | Defensible wording |
|---|---|---|---|---|
| ... | [n] | p./Fig. | CONFIRMED / REFUTED / UNCERTAIN | ... |
```
