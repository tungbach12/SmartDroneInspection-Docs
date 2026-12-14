#!/usr/bin/env python3
"""Assemble the Report 6 sources into the official Software User Guides format."""
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from export_common import render_word
from report_ooxml import parse_markdown

TEMPLATE_NAME = "Report6_Software User Guides.docx"
OUTPUT_NAME = "Report6SoftwareUserGuides.docx"
SOURCES = ["report-6-software-user-guides/" + name + ".md"
           for name in ("00-record-of-changes", "01-user-guides")]


def chapter_blocks(source):
    chapter = parse_markdown(source, strict_tables=False)
    # Bind an illustration to its own instructions. A text-only step ends
    # the group, so it cannot pull the next step onto a new page.
    start = None
    for index, block in enumerate(chapter):
        if block.kind == "paragraph" and block.text.startswith("**Step "):
            start = index
        elif block.kind == "heading":
            start = None
        elif block.kind == "image" and start is not None:
            for item in chapter[start:index + 1]:
                item.keep_with_next = True
            start = None
    return chapter


def blocks(reports):
    history = parse_markdown(reports / SOURCES[0], strict_tables=False)
    manual = chapter_blocks(reports / SOURCES[1])
    return history + manual


def export(template, reports, output):
    return render_word(template, reports, output, blocks(reports))


if __name__ == "__main__":
    from export_common import run_single
    run_single("report6", TEMPLATE_NAME, SOURCES, export, output_name=OUTPUT_NAME)
