---
name: vault-export
description: Export a lab-facing document from canonical vault Markdown to Word on an authorized OneDrive destination (export-clean-docx.py) or to Google Docs (export_gdoc.py), and pull a Google Doc back as Markdown for comparison. Use when the user explicitly authorizes the export in the current session; do not use for general document editing or unapproved external writes.
---

# Vault Export Skill

Controlled export of vault-side Markdown (hypothesis documents, SOPs, statements, standards) to the two external targets collaborators read: Word on OneDrive and Google Docs. The targets are equal. Choose by where the reader works: OneDrive Word for lab-canonical documents and anything with live reference-manager citations (`sync-docs` owns manuscript review rounds), Google Docs for collaborators who work there.

Both targets share one front end: your export script's Markdown cleaning and its hard gate (here a `clean_markdown` step and a `find_unresolved` check in `export-clean-docx.py`). A source with raw Zotero citekeys, unresolved Obsidian wikilinks, or stray tags is refused by either exporter.

- The gate ignores a `#` inside a Markdown link target, so a heading link such as `[text](#heading)` passes.
- The gate excludes fenced code blocks from tag/citekey/wikilink detection. If a false positive still occurs in prose, check whether the source genuinely contains a stray tag-like pattern and fix it there; never mutate code examples to work around the regex.
- Because fenced code is excluded from the gate, anything inside a fence reaches the export unchecked. Read fenced content before exporting.
- A refused citekey must be resolved to a proper APA citation by hand in the Markdown source. The scripts do not resolve authors automatically.

## Word on OneDrive

1. **Use your export script,** e.g. `operations/scripts/export-clean-docx.py <input_file.md> <output_file.docx>`.
2. **OneDrive destinations:** Take the destination from the project's own reference note, never from memory. Examples of the shape (replace with your project's paths):
    - **Project A:** `~/Library/CloudStorage/OneDrive-<org>/<shared-folder>/project-a/`
    - **Project B:** `~/Library/CloudStorage/OneDrive-<org>/<shared-folder>/project-b/`
3. **Export font:** Exports use a single declared font (the script's `EXPORT_FONT` constant) rather than the vault's internal display font. A `.docx` is editable, so the declared font must exist on the recipient's machine; otherwise Word substitutes silently while keeping the name, which mixes typefaces once a collaborator types and shifts page breaks between readers.
4. **Bookmarks:** The script removes pandoc's per-heading bookmarks, which Word draws as grey brackets, and keeps any that an internal link or field targets.

## Google Docs

A second script, e.g. `operations/scripts/export_gdoc.py`, drives Google's Workspace CLI, `gws`. Writes are dry runs until `--apply` is passed.

- **`create <source.md> --title T [--folder ID]`:** a new Doc in your Drive, in the same format as the Word export. The script builds the formatted `.docx` (APA headings as direct formatting, single spacing, compact paragraphs) and Drive converts it, so both targets share one formatter. The font is Arial (`--font`) here, because the Word export's font is not a Google Docs font. `--markdown` uploads raw Markdown instead, which gives Google's default look and is looser: a one-page statement can run to two pages that way. A Doc made from the `.docx` carries pandoc's curly quotes and bold heading text, so `pull --diff` reports those lines as changed.
- **`replace <source.md> <doc URL or ID> [--title T] [--docx]`:** replaces the entire body of an existing Doc in-place with the note, preserving the Doc ID, URL, and sharing permissions. Without `--docx`, headings become bold lines in the destination's body font (level 1 centered, level 3 italic), with line spacing set explicitly (`--line-spacing`, default 115), and lists/links are refused. Passing `--docx` builds the formatted `.docx` (same renderer as `create`) and uploads it in-place via `drive files update`, preserving lists, links, and tables on the same Doc URL. The `--docx` upload has three limits: Drive offers no revision check, so it overwrites any edit made in the Doc since the last `pull` (the native path refuses instead); treat comments anchored to text and pending suggestions as lost; and the font is Arial unless `--font` is set, with `--line-spacing` refused because the Word formatter sets spacing. Run `pull --diff` first and use it when no one else is editing. Refuses a Doc you do not own unless `--allow-not-owned` is passed.
- **`append <source.md> <doc URL or ID>`:** adds the note to the end of an existing Doc on a new page. Headings become bold lines in the destination's body font (level 1 centered, level 3 italic), so the addition matches a document that does not use heading styles. Line spacing is set explicitly (`--line-spacing`, default 115). It renders headings and plain paragraphs with bold or italic only. It refuses lists, tables, quotes, links, footnotes, code, and any asterisk, underscore emphasis, or backslash escape it cannot account for, so simplify the source rather than work around a refusal. In a Doc with several tabs it writes to the first tab.
- **`pull <doc> [--diff source.md] [--out PATH]`:** exports the Doc as Markdown with Google's escapes removed. `--diff` compares it with the gated vault note. `--out` refuses any path inside the vault.

**Copies first.** `replace` and `append` refuse a Doc your account does not own. To edit or add to a collaborator's document, copy it into your Drive and modify the copy. `--allow-not-owned` edits the original and needs the researcher's authorization for that specific document.

**Setup.** Install the Workspace CLI, add a Desktop OAuth client, and have the researcher run `gws auth login -s drive,docs` themselves. Keep the scopes to Drive and Docs. Agents never copy, read, or print the credential files.

**Known limits.** Prose, headings, lists, tables, footnotes, and inline code survive Markdown to Doc to Markdown. Code fences and callouts are flattened, and citations are plain text with no live Zotero fields. A local image uploads through `create` (paths resolve from the note's folder) but not through `create --markdown` or `append`, and `pull` returns it as a long base64 line. Comments and suggestions are not read back by `pull`; comments can be listed with `gws drive comments list`, and reading suggestions is untested.

## Boundaries

- **Vault Markdown is the single source of truth.** Never author an export from scratch, never restore the vault from a DOCX or a Doc, and never automate a merge of collaborator edits. `pull --diff` reports; the researcher decides what enters the vault.
- **Read-only by default.** Agents have read-only access to OneDrive and to collaborators' Google Docs. These two scripts are the narrow, explicit-authorization exception. Do not write to either target outside them, and do not use a chat connector or third-party MCP server to edit a Google Doc in their place.

## Verification

- **Post-export review is mandatory for both targets.** Re-open the exported DOCX, or read the Doc back with `pull`, and inspect the text and rendered pages. Check for AI-process commentary, decision-log framing, internal provenance, unresolved placeholders, broken citations, and layout problems the exporter cannot detect.
- **Page limits:** when a document has one, export a PDF and count pages. A Doc's default paragraph style can differ from its visible paragraphs. A PDF exported through the Drive API can begin with an extra page holding only the tab title ("Tab 1"); File > Download > PDF Document in Google Docs does not add it, so read page 1 before trusting an API page count.
