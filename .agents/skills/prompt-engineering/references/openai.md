# OpenAI / Codex

For Codex app and CLI workflows, start with the [Codex best practices](https://learn.chatgpt.com/guides/best-practices). Source-read 2026-10: useful task context includes the goal, relevant files or evidence, constraints, and completion criteria. For complex or ambiguous work, clarify the plan before implementation. Keep durable repository guidance in `AGENTS.md`.

For API prompt design, use [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering), the [model catalog](https://developers.openai.com/api/docs/models), and the exact model's prompting or migration guide. Identify model and client before recommending settings; account and client availability and local configuration need their own evidence. The [Codex changelog](https://learn.chatgpt.com/docs/changelog) announces new Codex models; pin the model your configuration uses until you have evaluated a bump.

For the GPT-6 family the exact-model guide is [Using GPT-6](https://developers.openai.com/api/docs/guides/latest-model). Source-read 2026-11-10: state how far the model may infer intent and scope; have it ask for approval after preparing a reviewable result; make precedence explicit ("The user's instructions take precedence over guidelines provided in a skill") and audit `AGENTS.md` and skill files; set a prose default because the Astra variant formats heavily; skip tests for "reversible, low-impact changes that mirror the implementation". Migration: Astra and Sol take no `none` effort, so use `low`, and `minimal` maps to `low` after comparison. The guide presents its prompts as a starting point to evaluate, not a carry-over from GPT-5.x. For Codex, it points to the OpenAI Docs skill's migrate command.

The [Codex cookbook guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) addresses custom API harness builders and names an older Codex model. Its starter prompt and rollout advice are scoped examples, not instructions to replace the active client's system prompt or impose older model behavior on a newer release.

Local policy: preserve repository authority and the requested model. When applicable OpenAI advice is unavailable, label any use of Anthropic's general principles as a fallback and leave OpenAI-specific facts unverified.

Freshness and review procedure: [source maintenance](source-maintenance.md).
