# Conditional project routing

Use this only after reading the live project authority. The table below is an invented example of how projects in one workspace might differ; replace it with your own routing and keep it current. If your workspace keeps committed studies and papers in separate folders, each carries a home, a tasks, and a decision-log note, and a paper may add a generated hypotheses note that is read-only. During a phased layout migration, look in the new location first and fall back to the old path when a project has not moved.

**Commit razor.** Work closing with a commit to a build or analysis repository goes to that repository's issue board (or its state file for a manuscript repository), never a vault checkbox. Analytic decisions live in the analysis repository; study and protocol decisions live in the study's decision log; paper framing, outlet, and authorship decisions live in the paper's decision log.

| Project pattern | Candidate task authority | Candidate decision authority |
|---|---|---|
| Manuscript project (example: "Paper 1") | `projects/paper-1/Manuscript Status.md` | the same file's decision sections |
| Study project (example: "Study 2") | `projects/study-2/Tasks.md` | `projects/study-2/Decision Log.md` |
| Methods project (example: "Toolbox") | `projects/toolbox/Tasks.md` | `projects/toolbox/Decision Log.md` |
| Single-file projects or areas | current action-items authority | the same file when it contains decisions |

Before routing, list the target file's actual headings and confirm the intended destination exists. If the path or heading differs, show the current options and stop for confirmation. Never create a heading merely to make a route work.
