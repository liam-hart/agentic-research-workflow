# Google / Gemini

Start with [Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies), [Choosing a model](https://aistudio.google.com/docs/choosing-a-model), and [Latest models](https://aistudio.google.com/docs/latest-model), then follow the [model index](https://aistudio.google.com/docs/models) to the exact model's guide. The [release notes](https://aistudio.google.com/docs/changelog) identify launches, migrations, and deprecations.

Source-read 2026-11: prompting is iterative. Make task instructions specific, supply needed context, and specify the response format. Use consistent representative examples when they clarify the task. Evaluate changes on the actual use case rather than treating a template as a guarantee.

For Gemini 3 and newer, Google advises direct wording without persuasive filler, one consistent delimiter style (XML tags or Markdown headings), long context first with the question last, and persona, constraints, and output format at the start of the prompt. Gemini 4 and Gemini 3.6+ ignore custom `temperature`, `top_p`, and `top_k` in favor of `thinking_level` and `response_schema`; leave earlier Gemini 3 models at their defaults. The page's fallback tip to raise temperature does not apply to those models, so rephrase instead.

Gemini 4 family notes (verified 2026-11):

- **Model guides and effort tiers.** Each variant has its own page under `https://aistudio.google.com/docs/models/` (`gemini-4-carbon`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-hydrogen`). Effort levels and defaults differ: Carbon and Argon cap at `high`; Neon and Hydrogen add `xhigh`. Never assume uniform levels or defaults across variants, read each page for current pricing and context limits, and set `max_output_tokens` high enough (for example 32,768 to 65,536) that `high` or `xhigh` thinking tokens do not starve the final output.
- **Native Office and OpenDocument inputs.** The Gemini API ingests Word, PowerPoint, Excel, and OpenDocument files alongside text, images, video, audio, and PDFs, and supports slicing a prompt or tool response by page range, worksheet tab, cell range, time interval, or content layer so a call processes and bills only the targeted slice.
- **Thought signatures.** Multi-turn tool use and agentic loops rely on opaque thought signatures to carry reasoning state across turns. Preserve model-returned thought or signature blocks intact across conversation history; stripping, truncating, or rewriting them degrades multi-step tool execution or causes API validation errors.
- **Deprecation and auto-routing.** Legacy aliases such as `gemini-2.5-pro` are scheduled to auto-route to a newer model at a stated date. Pin explicit model identifiers rather than relying on legacy aliases, whose reasoning depth and sampling behavior change silently on cutover.

Local policy: Gemini is the model family; Antigravity is a harness. API examples do not establish available Antigravity commands, tool names, delegation behavior, or effort settings. Verify those against the active client and its official documentation (the Antigravity docs cover subagents, hooks, rules, skills, permissions, sandbox, and the CLI reference). Keep local adaptation notes in your own files, not in Google's product facts.

If applicable Google guidance cannot be obtained, use Anthropic's general principles as a fallback, label that choice, and leave Gemini-specific settings or capabilities unverified. Do not make Gemini behave identically to Claude by copying model-specific instructions.

Freshness and review procedure: [source maintenance](source-maintenance.md).
