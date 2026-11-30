---
name: roadmap
description: Map every decision a project, study, or complicated feature needs before building, as a hierarchy of decision points from aims down to build detail, then resolve them top-down with the researcher and write a project brief for implementing agents. Use when the user asks to roadmap, scope, or plan out a project, study, or feature from the top down, or to continue an existing decision map. Do not use to scaffold a repository (init-project), to draft prose (hierarchical-draft), or for one isolated decision (collaborate).
---

# Roadmap

Front-load the deciding. Before anything is built, find every decision the work needs, arrange them from big picture to detail, and settle them from the top down. The implementing agent then starts with the whole picture and has far fewer chances to guess differently from the researcher.

Three stages, each ending at a gate the researcher confirms: **map** the decision points without resolving any, **resolve** them level by level, then write the **brief**. This skill is interactive only.

The artifact is a decision map and a project brief. A repository's `ROADMAP.md` is a different file that holds phases and is owned by `init-project`.

## Levels

Levels are steps on a why-and-how ladder. Level 1 is the big picture, and higher numbers are more detailed.

- **Level** is set by what a point is about. Each map declares its own levels: how many, a name for each, and the question each answers.
- **Parent** is found by asking "why are we deciding this?". It sits at the same level or above, and each point has at most one.
- **Names** come from the vocabulary of the job. A study might use Aim, Study design, Task design, Procedure, Build. A software feature might use Goal, Behavior, Interface, Implementation.

Scale is the band of levels a job covers. A whole study starts at level 1 and usually stops one level above build detail. A feature inside a mapped project inherits the upper levels from the project's map: its new points continue that map's ID sequence and take existing points as parents.

**Stopping rule.** A choice belongs on the map when resolving it differently would change another decision or be costly to reverse. Anything else is build detail: list it under "Parked until build" and go no deeper.

## Stage 0: Intake

1. Read the project's authorities and its decision log. For each settled decision, note what it settles and what it leaves open.
2. Apply the ambition rule (`.agents/rules/ambition.md`) to the top level: name the goal behind the stated goal and what would show the project succeeded, so the map does not stop at the request's altitude.
3. Propose the scale to the researcher: the levels with their names and questions, the top level, and the floor.
4. Agree where the map lives. The default is an index note plus one note per level beside the project's other authorities. Format: [card-format.md](references/card-format.md).

## Stage 1: Map

List decision points exhaustively, level by level, as cards. Resolve nothing, and recommend nothing.

- Write each title as a question. State the decision, why it matters, and the real options with one trade-off each. Include only options a competent person would defend.
- Give each card a permanent ID, level, parent, other dependencies, stakes, and status `open`.
- **Stakes** is `high` when the choice is costly to reverse or many points hang off it, and `low` otherwise.
- A point that is a fact to collect, not a choice, starts as `waiting` with what is needed and from whom.
- Record contradictions between existing notes under "Tensions found while mapping". Mapping reliably surfaces them.
- A lower point can constrain a higher one. List the dependency on both cards so they are resolved together.

**Prospective hazard and friction scan ("see the future").** Before running the check and presenting the map, look ahead for the problems that people usually find only during the build, a pilot, or review. Work through the draft cards one level at a time and ask each of the four domains below. Answer from what you know about how studies and software like this tend to fail, not only from what the project's notes already say.

1. **Measurement and estimand traps.** Latent confounds, order effects, timing jitter, or counterbalancing breaks that would corrupt the statistical model. Example: first-saccade retrieval latency picks up scene re-rendering between rooms unless retrieval is room-blocked.
2. **Cross-platform and projection collisions.** Features designed for 3D or VR that break when translated to 2D WebGL, a tablet or phone, or paper. Example: multi-tier VR shelving gave vertical overlap in the 2D top-down map.
3. **Participant UX and usability friction.** Points where participants predictably confuse the controls, misread the instructions, or tire. Example: choice-tile hover rings failed colour-vision-deficiency simulation until underline and ring markers were added.
4. **Governance and regulatory triggers.** Choices that silently require an unbudgeted IRB amendment, a survey-platform rebuild, or a change that leaves the consent form out of step with the procedure.

A hazard has one of two outcomes:

- It belongs to a card. Record it in that card's optional `**Hazards.**` paragraph ([card-format.md](references/card-format.md)). Every `stakes: high` card carries this paragraph, and its options say how each one avoids or accepts each listed hazard. Write `none found` for a domain only after you have checked it.
- It is a choice nobody has listed yet. Add a new card under the stopping rule. Finding these unasked questions is the main purpose of the scan.

The scan identifies hazards. It does not decide anything and it does not recommend an option.

Run `python3 scripts/check_map.py <index> <cards>...` from the skill folder before presenting.

**Gate 1.** Present the index: levels, tree, settled decisions, tensions, parked items, and the cards the hazard scan added. Ask what is missing or misplaced, starting with level 1, because everything below hangs off it. Set `map_approved` only when the researcher confirms.

## Stage 2: Resolve

One level at a time, from level 1 down, each level run as a `collaborate` queue session with the level's open points as the queue. That mode owns the order within a level, the pacing, and the recap; this stage adds what is specific to a decision map.

1. **Prepare in proportion to stakes.** For a high-stakes point, first write a short evidence brief: what the project's sources and prior decisions say for each option. A low-stakes point goes straight to the decision.
2. **Ask.** A recommendation is not an answer.
3. **Record the outcome** on the card and, for a decision, in the project's decision log under its own numbering.

| Status | Meaning | Recorded on the card |
|---|---|---|
| `open` | Not yet worked on | |
| `decided` | The researcher chose an option | The log entry |
| `deferred` | Deliberately left until something happens | What reopens it |
| `waiting` | Needs a fact or a person first | What is needed and from whom |
| `dropped` | A higher decision made it irrelevant | The decision that removed it |

Deferring with a named trigger is a legitimate outcome. The points waiting on one group are that group's meeting agenda.

**Gate 2, after each level.** A level is finished when none of its points is `open`. Then re-check every level below: which points are now dropped, which are new, and which options changed. Present that revision and wait for the researcher's confirmation before starting the next level.

If resolving a point shows that a higher decision was wrong, return to that level and re-gate it.

## Stage 3: Brief

When every level down to the floor is resolved, write the project brief beside the map. It is what an implementing agent reads first:

- every decision in top-down order, each with its reason and log entry;
- deferred and waiting points with what reopens them;
- what is out of scope, including the parked build detail.

State conclusions only; the rejected options stay in the map. Phases, issues, and tasks are made afterward by the tools that own them (`init-project` for a repository, the project's task authority otherwise).

## Boundaries

- Never set `decided` or `map_approved` from your own judgment. Each records something the researcher said.
- IDs, levels, parents, and dependencies are plain text. A link may be added for convenience, but nothing depends on one, so the map moves to GitHub issues unchanged (mapping in the card-format reference).
- IDs are permanent. Moving or re-levelling a point changes its fields, never its ID, and a dropped point keeps its ID.
- The map creates no tasks and uses no checkboxes.

## Verification

- `check_map.py` reports no problems: unique IDs, valid fields, existing parents and dependencies, and cards that match the index tree.
- Every decided card cites a log entry that exists.
- Every `stakes: high` card has a `**Hazards.**` paragraph that covers all four scan domains. `check_map.py` does not enforce this, so maps written before the scan still pass. Check it by reading the cards.
