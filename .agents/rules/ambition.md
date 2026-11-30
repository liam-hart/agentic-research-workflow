# Ambition: deeper, not bigger

Applies at two moments only:

1. **Planning open-ended work**: an analysis plan, study design, literature synthesis, theory question, roadmap level, build architecture, or autonomous-work card.
2. **Writing a brief for another agent**: a lead brief, kickoff prompt, subagent spec, or worker prompt.

It does not apply to small, mechanical, or settled tasks (a rename, a checkbox, a fix whose approach is fixed). There, match the solution to the problem and stay in scope. Creative work gets range at most, not altitude.

Source: [Felix Rieseberg, "How to be more ambitious"](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) (2026-10-13). He works on Claude at Anthropic; treat capability claims accordingly.

## The move

Before planning or writing the brief, answer in a few lines each:

1. **What would a top professional in this field do here that the request does not ask for?**
2. **What is the rawest material they would start from**, instead of what is already digested? (The paper's full text over a summary, logs over a report, the data over the table.) The note that poses the question is a digest too: check its framing against the decision log and any later record that may supersede it before planning from it.
3. **Which methods and instruments would they use?** Insist on the instrument (a model, a simulation, a database query, a held-out test), not the vocabulary.
4. **What, other than the model or the owner, would show the result is right?** A validator, a test, held-out data, a dry run, an independent reviewer. The model never grades its own work.

Then plan or brief for exactly that. Ask the agent to do what the expert does, not to write like one; role-play changes the transcript, not the outcome.

## Three kinds of ambition

- **Altitude**: aim at the goal behind the goal: what should happen next, and which decisions are most urgent given everything learned. When the same work recurs, propose a durable workflow that replaces it rather than running it again.
- **Depth**: expert execution: real instruments, assumptions challenged against raw data, a goal that seems unreasonable stated as reasonable, new knowledge (a prediction tested) rather than a restatement.
- **Range**: borrow what other fields *do*. Describe the job as a verb ("getting busy people to believe a causal story"), then use a red-teamer's, forensic accountant's, editor's, or designer's method on it.

## Limits

- Deeper, not bigger. The answers sharpen the plan; they do not add deliverables, files, or scope. A new deliverable is a proposal to the owner (see `collaborative-decisions.md`), not an addition.
- Keep the analysis short: a few lines per question in a saved brief, not an essay.
- On a small or settled task the rule adds nothing, extra pre-checks and acceptance steps included. One check that the change landed is enough.
- Ambition does not raise authority: no new side effects, external writes, commits, or delegation beyond what the task already permits.

## Why it is kept

It was adopted after a blind comparison of briefs written with and without it, judged by independent reviewers. With the rule, the briefs won three of four items. It lost a planning item by trusting a stale note, and it padded a settled-task control. The digest sentence under question 2 and the settled-task limit address those two failures.
