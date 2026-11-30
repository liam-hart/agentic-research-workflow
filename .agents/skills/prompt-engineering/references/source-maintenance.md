# Source resolution and maintenance

Detecting a documentation change never rewrites skills, role assignments, project policy, or model defaults. A person reviews each change first.

## Source order

1. Preserve local authority and the requested model and harness.
2. Read that model's applicable official prompting or migration guide, then its provider's general prompting guide. Use official harness docs for client behavior. A later date alone does not make a page applicable to a different model.
3. If applicable advice is missing or unresolved, use Anthropic's general prompting principles as the fallback. State the fallback and the uncertainty. It cannot establish another provider's model facts.
4. A dated mirror is evidence as of its retrieval date. Local experience is an observation with model, harness, date, task, and evaluation conditions; it does not become an official recommendation.

## Detection and freshness

If you track provider docs, keep a registry that maps each source to the local files that rely on it, and a receipt of the latest observation (page hash, retrieval date, review status). Store metadata only, never documentation bodies. Add the exact model guide when you adopt a new model; never silently replace an explicitly requested model with the latest release.

A source is usable as reviewed guidance only when its latest successful observation is fresh, its current hash has been reviewed, and its latest attempt succeeded. A failed request keeps the previous observation and cannot advance freshness. An unchanged page cannot clear a pending review. New links are review candidates, not trusted recommendations. Hash monitoring detects a change; it does not interpret it.

## Weekly review and adoption

Keep pending changes visible and review them on a regular cadence. Read the changed official sections and follow relevant new model links. For each affected recommendation, decide whether to update, retain with an explanation, or remove it. Cite the applicable official page in the consumer reference and keep provider advice separate from local policy. When behavior changes, compare affected prompts on representative normal, ambiguous, and boundary cases, and record the actual model, harness, and outcome. Source review alone does not prove a performance improvement.

Acknowledge a hash only after reviewing the exact observed version and its consumers. Never acknowledge every source just to get a green report. Record substantive changes, reviewed-with-no-change decisions, and the evaluation evidence or its limits in your session record.
