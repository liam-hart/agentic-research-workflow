#!/usr/bin/env python3
"""Fill a letterhead .docx you supply with the text of a letter.

The skill ships no letterhead and no signature. Pass your own letterhead
template with ``--template`` (required) and, optionally, your own signature
image with ``--signature-image``; without the image, ``[signature]`` blocks stay
blank for a handwritten signature.

The letter is read from a Markdown note or a plain-text file. Blocks are separated
by blank lines; lines inside a block become line breaks. The first block is the
date. A block that is exactly ``[signature]`` leaves room for a handwritten or
pasted signature.

From a note, the letter is the text after the YAML front matter up to the first
``---`` rule, with heading lines (``#``) and callout lines (``>``) dropped.

The template's first three body paragraphs must be a date, a salutation or address
block, and a paragraph of running prose; their formatting is reused. Footer
placeholders it may carry: ``Department Name`` (``--unit``), a paragraph starting
``Street Address`` (``--address``), and one starting ``Phone:`` (``--phone``).

Requires python-docx:
    uv run --no-project --with python-docx python build_letter_docx.py ...
"""

from __future__ import annotations

import argparse
import copy
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Inches, Pt
    from docx.text.paragraph import Paragraph
except ImportError:  # pragma: no cover - dependency message
    sys.exit(
        "python-docx is not installed. Run with: "
        "uv run --no-project --with python-docx python " + " ".join(sys.argv)
    )

SIGNATURE_MARKER = "[signature]"
# A single-line block at least this long is running prose, not an address or salutation.
PROSE_MIN_CHARS = 100
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"


def letter_blocks(text: str) -> list[list[str]]:
    """Return the letter as blocks of lines, dropping note scaffolding."""
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        try:
            end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        except StopIteration:
            sys.exit("Front matter opens with '---' but never closes.")
        lines = lines[end + 1 :]

    blocks: list[list[str]] = []
    current: list[str] = []
    for raw in lines:
        line = raw.rstrip()
        if line.strip() == "---":
            break
        if line.startswith(("#", ">")):
            continue
        if not line.strip():
            if current:
                blocks.append(current)
                current = []
            continue
        current.append(re.sub(r"\*\*(.+?)\*\*", r"\1", line.strip()))
    if current:
        blocks.append(current)
    if not blocks:
        sys.exit("No letter text found in the input.")
    return blocks


def fill_paragraph(template, lines: list[str]):
    """Copy a template paragraph and replace its content with the given lines."""
    para = copy.deepcopy(template)
    first_run = para.find(qn("w:r"))
    run_props = first_run.find(qn("w:rPr")) if first_run is not None else None
    for child in list(para):
        if child.tag != qn("w:pPr"):
            para.remove(child)

    run = para.makeelement(qn("w:r"), {})
    if run_props is not None:
        run.append(copy.deepcopy(run_props))
    for index, line in enumerate(lines):
        if index:
            run.append(run.makeelement(qn("w:br"), {}))
        text = run.makeelement(qn("w:t"), {XML_SPACE: "preserve"})
        text.text = line
        run.append(text)
    para.append(run)
    return para


def set_paragraph_text(paragraph, text: str) -> None:
    """Replace a paragraph's text while keeping the first run's formatting."""
    runs = paragraph.runs
    if not runs:
        paragraph.add_run(text)
        return
    runs[0].text = text
    for run in runs[1:]:
        run.text = ""


def add_side_by_side_signatures(
    doc, section, signer1_lines: list[str], signer2_lines: list[str]
) -> None:
    """Insert a two-column borderless table for co-signed letters."""
    table = doc.add_table(rows=1, cols=2)
    tblPr = table._tbl.tblPr
    tblBorders = parse_xml(
        r"""
        <w:tblBorders %s>
            <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>
        </w:tblBorders>
    """
        % nsdecls("w")
    )
    tblPr.append(tblBorders)

    if section is not None:
        section.addprevious(table._tbl)

    for cell, lines in zip(
        (table.cell(0, 0), table.cell(0, 1)),
        (signer1_lines, signer2_lines),
        strict=True,
    ):
        p = cell.paragraphs[0]
        if "Body" in [style.name for style in doc.styles]:
            p.style = doc.styles["Body"]
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        p.add_run("\n\n")
        for i, line in enumerate(lines):
            if i > 0:
                p.add_run("\n")
            r = p.add_run(line)
            r.font.size = Pt(9.5)


def fill_body(
    doc,
    blocks: list[list[str]],
    side_by_side: bool = False,
    compact: bool = False,
    signature_image: Path | None = None,
) -> None:
    body = doc.element.body
    paragraphs = body.findall(qn("w:p"))
    if len(paragraphs) < 3:
        sys.exit(
            "Template body has fewer than three paragraphs; cannot find its styles."
        )
    date_tpl, block_tpl, prose_tpl = paragraphs[0], paragraphs[1], paragraphs[2]
    for para in paragraphs:
        body.remove(para)

    section = body.find(qn("w:sectPr"))

    has_dual_signers = (
        len(blocks) >= 4
        and blocks[-4] == [SIGNATURE_MARKER]
        and blocks[-2] == [SIGNATURE_MARKER]
    )
    use_side_by_side = side_by_side and has_dual_signers

    body_blocks = blocks[:-4] if use_side_by_side else blocks

    for index, lines in enumerate(body_blocks):
        if lines == [SIGNATURE_MARKER]:
            para = fill_paragraph(block_tpl, ["", ""])
            if signature_image is not None:
                Paragraph(para, doc._body).add_run().add_picture(
                    str(signature_image), width=Inches(1.6)
                )
        elif index == 0:
            para = fill_paragraph(date_tpl, lines)
        elif len(lines) == 1 and len(lines[0]) >= PROSE_MIN_CHARS:
            para = fill_paragraph(prose_tpl, lines)
        else:
            para = fill_paragraph(block_tpl, lines)

        if compact:
            pPr = para.find(qn("w:pPr"))
            if pPr is not None:
                sp = pPr.find(qn("w:spacing"))
                if sp is not None:
                    sp.set(qn("w:before"), "120")
                else:
                    sp = OxmlElement("w:spacing")
                    sp.set(qn("w:before"), "120")
                    pPr.append(sp)

        if section is not None:
            section.addprevious(para)
        else:
            body.append(para)

    if use_side_by_side:
        add_side_by_side_signatures(doc, section, blocks[-3], blocks[-1])


def fill_header_footer(
    doc, date: str, unit: str | None, address: str | None, phone: str | None
):
    section = doc.sections[0]
    parts = [
        section.footer,
        section.first_page_footer,
        section.even_page_footer,
        section.header,
        section.first_page_header,
        section.even_page_header,
    ]
    for part in parts:
        for paragraph in part.paragraphs:
            text = paragraph.text.strip()
            if unit and text == "Department Name":
                set_paragraph_text(paragraph, unit)
            elif address and text.startswith("Street Address"):
                set_paragraph_text(paragraph, address)
            elif phone and text.startswith("Phone:"):
                set_paragraph_text(paragraph, f"Phone: {phone}")
            elif re.fullmatch(r"[A-Z][a-z]+ \d{1,2}, \d{4}", text):
                # Continuation-page header carries the letter date.
                set_paragraph_text(paragraph, date)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "letter", type=Path, help="Markdown note or text file holding the letter"
    )
    parser.add_argument("--out", type=Path, required=True, help="Output .docx path")
    parser.add_argument(
        "--template",
        type=Path,
        required=True,
        help="Your own letterhead .docx (no template is bundled)",
    )
    parser.add_argument(
        "--signature-image",
        type=Path,
        help="Optional signature image (PNG or JPG) placed at each [signature] block",
    )
    parser.add_argument("--unit", help="Replaces 'Department Name' in the footer")
    parser.add_argument("--address", help="Replaces the footer address line")
    parser.add_argument("--phone", help="Replaces the footer phone number")
    parser.add_argument(
        "--side-by-side",
        action="store_true",
        help="Format dual co-signers in a side-by-side table",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Use compact 6pt paragraph spacing instead of 12pt",
    )
    args = parser.parse_args()

    if not args.template.is_file():
        sys.exit(f"Template not found: {args.template}")
    if args.signature_image is not None and not args.signature_image.is_file():
        sys.exit(f"Signature image not found: {args.signature_image}")
    blocks = letter_blocks(args.letter.read_text(encoding="utf-8"))

    doc = Document(str(args.template))
    fill_body(
        doc,
        blocks,
        side_by_side=args.side_by_side,
        compact=args.compact,
        signature_image=args.signature_image,
    )
    fill_header_footer(doc, blocks[0][0], args.unit, args.address, args.phone)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(args.out))

    words = sum(
        len(line.split())
        for block in blocks
        for line in block
        if line != SIGNATURE_MARKER
    )
    print(
        f"Wrote {args.out} ({len(blocks)} blocks, {words} words including header and signature)"
    )
    if not args.unit:
        print("NOTE: footer still reads 'Department Name'; pass --unit.")


if __name__ == "__main__":
    main()
