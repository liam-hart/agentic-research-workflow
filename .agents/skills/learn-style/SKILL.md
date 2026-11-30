---
name: learn-style
description: Learn the researcher's authorial voice from a direct revision or approved writing sample. Use when the researcher provides an original agent draft and their approved version, edits an AI-written email or academic passage, asks to capture a style lesson, or supplies a representative sample for an approved exemplar bank.
---

# Learn Style

Turn the researcher's revisions and approved samples into durable, principle-driven style rules and exemplars. Run interactively. Propose durable changes; wait for the researcher's approval before writing any rule or exemplar.

## 1. Establish the comparison

Choose the email or academic track. Obtain `[Original Agent Draft]` and `[Approved Version]`. If the researcher provides only an approved sample, compare it against the current rules and closest exemplar rather than inventing a synthetic original.

## 2. Analyze the delta

Separate meaning from form. Identify structural cuts, pruned pleasantries or hype, phrasing substitutions, epistemic calibration, delegation shifts, formatting changes, and audience modulation.

**Hard filter:** Do not generalize typos, factual corrections, study-specific parameters, collaborator names, dates, or one-off logistical accommodations into voice rules.

## 3. Consolidate first, append last

Current models generalize cleanly from sharp principles; append-only micro-rules degrade voice quality through clutter and overfitting. Before proposing any new rule text:

1. **Check existing coverage:** Read your style rule for the track (for example `.agents/rules/writing-style-email.md`, a recipient-modulation reference, or `.agents/rules/writing-style-academic.md`). If an existing principle already covers the delta, propose **no rule edit** (exemplar-only if the pair is uniquely illustrative, or no change at all).
2. **Tighten or merge before adding:** Prefer refining or merging an existing bullet over appending a new one. Keep each audience section to about four to six crisp principles; if adding a lesson would crowd a section, propose merging or pruning redundant bullets in the same pass.
3. **Keep rules project-agnostic:** Never embed specific study names, dates, apparatus items, or multi-sentence verbatim quotes in rule prose. Cite at most a short illustrative phrase.

## 4. Ask for approval

Present:
- the observed delta (meaning vs. form separated),
- the exact proposed rule edit (or an explicit recommendation of *exemplar-only* or *no change*),
- the proposed exemplar path (if adding one), and
- any privacy or provenance concern.

Ask the researcher to approve, revise, or reject. **Silence is not approval.**

## 5. Apply the approved update

After approval only:

- Edit your academic style rule for academic prose, your universal email style rule for email voice, or your recipient-modulation reference for audience-specific principles. Keep an always-loaded rule file under any size cap your harness enforces.
- When saving a new exemplar, place it under `resources/style-exemplars/emails/` or `academic/` using the next unique two-digit prefix (verify no prefix collision first).
- Use consistent exemplar front matter: `type: style-exemplar`, `track: email | academic`, a `recipient_mode` for the email track (for example student, peer collaborator, advisor, external faculty, organization leadership), `source`, and `approved: YYYY-MM-DD`.
- Include `## Original Agent Draft`, `## Approved Version`, and `## Learned Rules` when privacy permits; otherwise store a minimal diff or structural summary and link the canonical source. Omit personal phone numbers, street addresses, and full institutional signature blocks from exemplars.

Never alter the original sent or approved message merely to make it conform. Explain historical exceptions in the exemplar.

## 6. Verify and close out

Re-read for redundancy, contradictions (especially around signatures, bolding, and channel norms), faithful meaning, and privacy. Validate this skill and any generated skill bridges when it changes. Use targeted staging only; never push without explicit authorization. Append the required walkthrough to the active handoff.

## Boundaries

- Daily notes and literature notes remain read-only.
- `status: sent` or `ready-to-send` does not itself authorize a new learning update.
- Do not copy raw literature, full email threads, credentials, personal phone or address signatures, sensitive personal data, or protected instrument text into the bank.
- Keep style learning separate from factual or policy correction.
