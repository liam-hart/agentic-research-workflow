---
name: zotero-manager
description: "Manage Zotero discovery, metadata, attachments, missing-evidence diagnosis, and MinerU acquisition or synchronization. Use when the user must find or repair a library item or determine whether local evidence exists; route complete source ingestion to your literature wiki's ingest workflow."
---

# Zotero Manager

Use this skill to discover Zotero items, verify metadata, resolve attachments, diagnose whether local MinerU evidence exists, and coordinate evidence acquisition or synchronization. It does not ingest or certify source notes.

## Guidelines

1. **Resolve identity and evidence state**:
   - Match citekey, Zotero parent key, DOI, normalized title, year, and creators before treating records as the same source.
   - Check demand-driven local `LLM Wiki` construct or question briefs and the reference-trimmed local MinerU mirror first, using your own search script over the mirror (for example `operations/scripts/search_mineru.py`).
   - When evidence is missing, resolve the Zotero parent and markdown attachment, diagnose acquisition state, and coordinate MinerU generation or sync.
   - Stop before synthesis. “Ingest the next paper” routes directly to your literature wiki's ingest workflow; do not draft or certify wiki prose here.

2. **Search and exclusion preference**:
   - Prioritize the `.md` mirrors in the `.raw/zotero/` folders through your search script rather than calling expensive PDF text retrieval tools. Have the script exclude utility collections (an academic-skills collection, an archive collection) by default, with an explicit flag to include them.
   - Never call a full-text tool on a Zotero parent key: it can silently return PDF text instead of the MinerU markdown. Resolve the markdown attachment path first. Never copy raw PDF or MinerU text into the research vault.
   - When the MinerU markdown mangles an equation, figure, or rasterized table (a table image or a stripped equation), a multimodal harness may inspect the local PDF page, found through the attachment path, to verify the claim without copying raw PDF text into the vault.

3. **Attachment parenting, duplicate merges, and pre-trash safety**:
   - **Do not re-parent PDFs that already sit in Zotero's local storage by uploading them again** (an add-from-file call uploads to Zotero cloud storage and can hit the free-tier quota, leaving new parents with no child attachment). Create bibliographic parents from a DOI or metadata, read back that each has at least one live child before trashing any standalone attachment, and link local standalone PDFs by dragging them onto the parents in Zotero Desktop. Guard delete calls in your harness.
   - **Merge into the older or locked master.** Choose the older item, or one tied to a manuscript or publication list, as the merge survivor so Better BibTeX does not mint `-a` citekey suffixes on a younger survivor.
   - **Gate Trash emptying and citekey refreshes on a database health check.** Before emptying Zotero Trash or batch-refreshing Better BibTeX citekeys, run your health script (for example `operations/scripts/verify_zotero_health.py`) and require a clean pass. It should cover the personal library only unless told to include groups, so rerun with groups included before emptying a group library's trash. It should classify every trashed item, collection, and saved search as safe or blocking, block on a live item whose only PDFs are missing from disk, and exit non-zero when the database cannot be trusted. Any non-zero exit means do not empty. Re-home any `[MinerU]` `.md` linked files out of trashed `storage/<KEY>/` folders before emptying Trash.

4. **Maintenance boundary**:
   - Metadata repair, attachment linking, index refreshes, and missing-evidence diagnosis are in scope. Hub or brief drafting, semantic fidelity certification, construct promotion, and multi-paper batch audits are not.

5. **Discovery**:
   - Semantic search may identify related library items, but discovery results are candidates rather than evidence. Confirm claims against local full text before synthesis.

6. **Save-time abstract highlighting** (human workflow; remind when coaching intake):
   - At save, highlight the abstract sentence(s) that motivated keeping the paper.
   - Yellow for the triggering claim/finding; Purple if the trigger is a personal research idea.
   - Full rule: your project's reading-and-notes workflow note.

7. **Linter and sync**:
   - Use current repository scripts and authorities for abstract linting, health checks, citekey synchronization, and MinerU sync. This skill does not carry schedule or command authority.

## Verification

- Records treated as the same source match on citekey, Zotero parent key, DOI, normalized title, year, and creators.
- Any parent created for a standalone PDF has at least one verified live child attachment before any bare attachment is trashed, and the health check passes before Trash is emptied.
- Whether local evidence exists is stated from what was read, not assumed.
- Discovery results are labelled as candidates until confirmed against local full text.
- Nothing was ingested, drafted, or certified here.
