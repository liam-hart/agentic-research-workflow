# Decision Map Format

Read this when creating a map or adding cards. `scripts/check_map.py` parses exactly this format.

## Index note

Frontmatter carries `type: decision-map`, `status`, `scale`, `levels`, and `map_approved` (blank until the researcher confirms). Sections, in order:

1. **Levels in this map.** A table of level number, name, the question it answers, and the number of points.
2. **How a decision point is recorded.** The field definitions, so the map explains itself to a reader outside the project.
3. **The tree.** A nested bullet list. Indent two spaces per depth, and write each line as `- DP-001 [1] Title as a question?`, where the bracket holds the level.
4. **Already settled.** A table of log entry, what it settles, and what it leaves open.
5. **Parked until build.**
6. **Tensions found while mapping.**

## Card

One note per level holds that level's cards. The heading may be `##` or `###`, so cards can be grouped under section headings.

```markdown
## DP-014 · What is the task built on?

Level 3 · Parent: DP-005 · Also depends on: DP-013, DP-015

Stakes: high · Status: open

**The decision.** What is being chosen, in two or three sentences, including what earlier decisions already fix.

**Why it matters.** What this choice sets for the rest of the project, and what goes wrong if it is chosen badly.

**Hazards.**
- Measurement: what could corrupt the estimand or model, or `none found`.
- Projection: what breaks in 2D, on a tablet or phone, or on paper, or `none found`.
- Participant UX: where participants will be confused or fatigued, or `none found`.
- Governance: any IRB, survey-platform, or consent consequence, or `none found`.

**Options**
- **Short name.** What it gives. What it costs.
- **Short name.** What it gives. What it costs.
```

Field rules:

- `Parent` is one ID or `none`. `Also depends on` is a comma-separated list of IDs or `none`.
- `Stakes` is `high` or `low`.
- `Status` begins with one of `open`, `decided`, `deferred`, `waiting`, `dropped`, followed by its detail in brackets: `decided (T-006)`, `deferred (after the prototype review)`, `waiting (weekly hours from the tech team)`, `dropped (by T-006)`.
- `**Hazards.**` holds the findings of the Stage 1 prospective hazard scan. It is required on a high-stakes card and optional on a low-stakes one. Use one plain bullet per domain, with the domain name first, and never a checkbox. The paragraph is ordinary body text: `check_map.py` reads only the heading and the two field lines, so cards with or without it parse identically, and older maps need no change.
- For a high-stakes point, the evidence brief goes under a `**Evidence**` heading between "Hazards" (or "Why it matters" when there is none) and "Options" when the point is being resolved.

## Moving a map to GitHub

| Map | GitHub |
|---|---|
| Card | Issue, with the card body as the issue body |
| ID | Kept in the title; the issue number becomes the working reference |
| Level | A `level` label or a project field |
| Parent | Sub-issue of the parent's issue |
| Also depends on | "Blocked by" relationships |
| Stakes | A label or a project field |
| Status | Project status field; the detail goes in a comment |
| Hazards | Stays in the issue body; optionally add a `hazard:<domain>` label for each domain that has a finding |
