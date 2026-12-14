#!/usr/bin/env python3
"""Assemble seven Report 3 sources into the official SRS document format."""
from itertools import pairwise
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from export_common import render_word
from report_ooxml import parse_markdown

TEMPLATE_NAME = "Report3_Software Requirement Specification.docx"
OUTPUT_NAME = "Report3SoftwareRequirementSpecification.docx"
SOURCES = ["report-3-software-requirement-specification/" + name + ".md" for name in (
    "00-record-of-changes", "01-overall-description",
    "02-user-requirements", "03-functional-requirements", "04-non-functional-requirements",
    "05-requirement-appendix")]


TABLE_WIDTHS = {
    ("Lifecycle Entity", 3): (1750, 2150, 5032),
    ("Domain & Feature", 4): (1750, 1850, 2500, 2704),
    ("Portal / Client Interface", 4): (1850, 1450, 3332, 2300),
    ("Hardware / Telemetry Feed", 4): (1950, 1750, 1750, 3482),
    ("Artifact Category", 4): (2000, 1750, 1650, 3532),
    ("External Interface", 3): (2050, 1850, 5032),
    ("NFR ID", 6): (810, 1810, 1980, 1590, 1400, 1460),
    ("Product Feature", 6): (850, 2150, 750, 750, 3432, 1150),
    ("Reference Source", 3): (2400, 1750, 4782),
    ("Use Case Element", 2): (2100, 6832),
    ("ID", 2): (1050, 8032),
}


def blocks(reports):
    result = []
    for relative in SOURCES:
        result.extend(parse_markdown(reports / relative, strict_tables=False))
    for block in result:
        if block.kind == "heading" and block.text in {"2. User Requirements", "4. Non-Functional Requirements"}:
            block.page_break_before = True
        if block.kind == "table" and block.rows:
            key = (block.rows[0][0], len(block.rows[0]))
            if key in TABLE_WIDTHS:
                block.table_widths = TABLE_WIDTHS[key]
    for image, caption in pairwise(result):
        if (image.kind == "image" and image.text.startswith("assets/screens/")
                and caption.kind == "paragraph" and caption.text.lstrip("*").startswith("Figure 3.")):
            image.keep_with_next = True
    return result


def export(template, reports, output):
    return render_word(template, reports, output, blocks(reports))


if __name__ == "__main__":
    from export_common import run_single
    run_single("report3", TEMPLATE_NAME, SOURCES, export, output_name=OUTPUT_NAME)
