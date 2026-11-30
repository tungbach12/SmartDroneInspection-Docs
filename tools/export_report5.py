#!/usr/bin/env python3
"""Export the Report 5 test workbook with lossless round data and original styles."""
from pathlib import Path
import re
import sys
from collections import Counter

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from export_common import number
from report_ooxml import Spreadsheet, descendants, find_table, key_values, parse_markdown, plain, tables

TEMPLATE_NAME = "Report5_Test Report.xlsx"
SOURCES = ["report-5-test-report"]
STATUS = {"Passed", "Failed", "Pending", "N/A"}
# Report 3 defines twenty-four atomic product features (FE-01..FE-24, sections 3.2-3.25)
# distributed across the four team members' deliverables. The supplied template ships two
# feature sheets; the generated workbook gives each Report 3 feature its own sheet, so sheet N tests FE-0N.
FEATURE_SHEETS = [f"Feature {n}" for n in range(1, 25)]
CASE_HEADER = ["Test Case ID", "Test Case Description", "Test Case Procedure",
               "Expected Results", "Pre-conditions", "Round 1", "Test date", "Tester",
               "Round 2", "Test date", "Tester", "Round 3", "Test date", "Tester", "Note"]
# Row 15 is the template's own empty spacer between the Sub total and the
# coverage rows; cloning it keeps the original vertical spacing.
BLANK_SPACER_ROW = 15
V29_ROUND3_CASE_IDS = {"WF3-018", "WF3-019"}
POST_ROUND1_CASE_IDS = V29_ROUND3_CASE_IDS | {
    "WF1-023",
    "WF1-024",
    "WF2-021",
    "WF2-022",
    "WF2-023",
    "WF2-024",
    "WF2-025",
    "WF2-026",
    "WF2-027",
    "WF2-028",
    "WF2-029",
    "WF2-030",
    "WF2-031",
    "WF2-032",
    "WF2-033",
    "WF2-034",
    "WF2-035",
    "WF2-036",
    "WF2-037",
    "WF3-020",
    "WF3-021",
    "WF3-022",
    "WF3-023",
    "WF3-024",
    "WF3-025",
    "WF3-032",
    "WF3-033",
    "WF3-034",
    "WF3-035",
    "WF3-036",
    "WF3-037",
    "WF3-038",
    "WF3-039",
    "WF3-040",
    "WF3-041",
    "WF3-042",
    "WF3-043",
    "WF3-044",
}


def set_col_widths(book, sheet_name, widths):
    """Set explicit worksheet column widths, splitting spanned <col> ranges cleanly."""
    sheet = book.sheet(sheet_name)
    cols_nodes = [n for n in sheet.documentElement.childNodes if getattr(n, "localName", None) == "cols"]
    if not cols_nodes:
        return
    cols_el = cols_nodes[0]
    doc = sheet
    ns = cols_el.namespaceURI
    new_specs = []
    for node in list(cols_el.childNodes):
        if getattr(node, "localName", None) != "col":
            continue
        cmin = int(node.getAttribute("min"))
        cmax = int(node.getAttribute("max"))
        attrs = {node.attributes.item(i).name: node.attributes.item(i).value for i in range(node.attributes.length)}
        cuts = sorted(c for c in widths if cmin <= c <= cmax)
        if not cuts:
            new_specs.append(attrs)
        else:
            cur = cmin
            for c in cuts:
                if cur < c:
                    seg = dict(attrs, min=str(cur), max=str(c - 1))
                    new_specs.append(seg)
                seg = dict(attrs, min=str(c), max=str(c), width=str(widths[c]), customWidth="1")
                new_specs.append(seg)
                cur = c + 1
            if cur <= cmax:
                new_specs.append(dict(attrs, min=str(cur), max=str(cmax)))
        cols_el.removeChild(node)
    for spec in new_specs:
        el = doc.createElementNS(ns, "col")
        for k, v in spec.items():
            el.setAttribute(k, v)
        cols_el.appendChild(el)


def set_fit_to_page(book, sheet_name, width=1, height=0):
    """Scale worksheet columns cleanly onto landscape/portrait page width without clipping."""
    sheet = book.sheet(sheet_name)
    root = sheet.documentElement
    ns = root.namespaceURI
    spr_list = [n for n in root.childNodes if getattr(n, "localName", None) == "sheetPr"]
    if spr_list:
        spr = spr_list[0]
    else:
        spr = sheet.createElementNS(ns, "sheetPr")
        root.insertBefore(spr, root.firstChild)
    psp_list = [n for n in spr.childNodes if getattr(n, "localName", None) == "pageSetUpPr"]
    psp = psp_list[0] if psp_list else sheet.createElementNS(ns, "pageSetUpPr")
    if not psp_list:
        spr.appendChild(psp)
    psp.setAttribute("fitToPage", "1")
    for ps in descendants(sheet, "pageSetup"):
        ps.setAttribute("fitToWidth", str(width))
        ps.setAttribute("fitToHeight", str(height))
        if ps.hasAttribute("scale"):
            ps.removeAttribute("scale")


def validate_cases(report_dir):
    index = find_table(report_dir / "01-test-cases/test-case-list.md", "No")
    if index[0] != ["No", "Function Name", "Sheet Name", "Description", "Pre-Condition"]:
        raise ValueError("Report 5 case index columns do not match the official template")
    routes = {}
    for row in index[1:]:
        case = re.search(r"WF\d-\d{3}", row[1])
        feature = re.search(r"FE-\d{2}", row[1])
        if not case or not feature or plain(row[2]) not in FEATURE_SHEETS:
            raise ValueError(f"Invalid Report 5 index row: {row}")
        if case[0] in routes:
            raise ValueError(f"Duplicate Report 5 index ID: {case[0]}")
        if plain(row[2]) != f"Feature {int(feature[0][3:])}":
            raise ValueError(
                f"Case {case[0]} ({feature[0]}) must sit on sheet "
                f"Feature {int(feature[0][3:])}, not {row[2]}")
        routes[case[0]] = (plain(row[2]), feature[0])
    cases = {sheet: [] for sheet in FEATURE_SHEETS}
    ids, summaries = set(), {}
    feature_files = sorted((report_dir / "03-features").glob("fe-*.md"))
    if len(feature_files) != len(FEATURE_SHEETS):
        raise ValueError(f"Report 5 must have exactly {len(FEATURE_SHEETS)} FE-specific sources")
    for path in feature_files:
        text = path.read_text(encoding="utf-8")
        heading = re.search(r"^# (FE-\d{2}):", text, re.M)
        if heading is None:
            raise ValueError(f"Missing FE title: {path}")
        for table in tables(path):
            if table[0] == ["Cell", "Label", "Value"]:
                values = {plain(row[0]): plain(row[2]) for row in table[1:]}
                sheet = re.search(r"Values for the `([^`]+)` summary", text)
                if sheet:
                    if not values.get("B2") or not values.get("B3"):
                        raise ValueError(f"Empty sheet summary: {path}")
                    expected_sheet = f"Feature {int(heading[1][3:])}"
                    if sheet[1] != expected_sheet:
                        raise ValueError(
                            f"{heading[1]} summary belongs on {expected_sheet}, "
                            f"not {sheet[1]}: {path}")
                    summaries[sheet[1]] = values
            if table[0][0] != "Test Case ID":
                continue
            if table[0] != CASE_HEADER:
                raise ValueError(f"Execution columns differ from the 15 official columns: {path}")
            for row in table[1:]:
                # Repeated date/tester headers are positional, never dictionary keys.
                if row[0] in ids or row[0] not in routes:
                    raise ValueError(f"Duplicate or unindexed case: {row[0]}")
                route, feature = routes[row[0]]
                if feature != heading[1]:
                    raise ValueError(f"Case {row[0]} assigned to wrong FE source")
                for start in (5, 8, 11):
                    if row[start] not in STATUS:
                        raise ValueError(f"Invalid round status for {row[0]}")
                    if row[start] in {"Passed", "Failed"} and (not row[start + 1] or not row[start + 2]):
                        raise ValueError(f"Executed round lacks date/tester for {row[0]}")
                    if row[start] == "Pending" and (row[start + 1] or row[start + 2]):
                        raise ValueError(f"Unexecuted round has date/tester for {row[0]}")
                    if row[start + 1] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row[start + 1]):
                        raise ValueError(f"Invalid test date for {row[0]}")
                ids.add(row[0])
                cases[route].append((feature, row, path))
    if ids != set(routes):
        raise ValueError(f"Missing cases: {set(routes) - ids}")
    for name in cases:
        if name not in summaries:
            raise ValueError(f"Missing summary source for {name}")
    round1_counts = Counter(
        row[5] for group in cases.values() for _, row, _ in group if row[5] in STATUS
    )
    round3_counts = Counter(
        row[11] for group in cases.values() for _, row, _ in group if row[11] in STATUS
    )
    historical_round1_counts = Counter(
        row[5]
        for group in cases.values()
        for _, row, _ in group
        if row[0] not in POST_ROUND1_CASE_IDS and row[5] in STATUS
    )
    round3_executed_counts = Counter(
        row[11]
        for group in cases.values()
        for _, row, _ in group
        if row[11] in {"Passed", "Failed"}
    )
    v29_round3_counts = Counter(
        row[11]
        for group in cases.values()
        for _, row, _ in group
        if row[0] in V29_ROUND3_CASE_IDS and row[11] in STATUS
    )
    stats = find_table(report_dir / "02-test-statistics/test-statistics.md", "No")
    current_round1 = next(
        row for row in stats[1:] if plain(row[0]).lower().replace(" ", "") == "currentround1subtotal"
    )
    subtotal = next(
        row for row in stats[1:] if plain(row[0]).lower().replace(" ", "") == "historicalround1subtotal"
    )
    current = next(
        row for row in stats[1:] if plain(row[0]).lower().replace(" ", "") == "currentinventory"
    )
    round3_executed = next(
        row for row in stats[1:] if plain(row[0]).lower().replace(" ", "") == "round3executedcases"
    )
    round3 = next(row for row in stats[1:] if plain(row[0]).lower().replace(" ", "") == "v29round3cases")
    current_round1_recorded = [int(plain(value)) for value in current_round1[2:]]
    current_round1_expected = [round1_counts[s] for s in ("Passed", "Failed", "Pending", "N/A")] + [len(ids)]
    if current_round1_recorded != current_round1_expected:
        raise ValueError(f"Recorded current Round 1 statistics {current_round1_recorded} differ from source statuses {current_round1_expected}")
    current_round3 = next(
        (row for row in stats[1:] if plain(row[0]).lower().replace(" ", "") == "currentround3subtotal"),
        None,
    )
    if current_round3 is not None:
        current_round3_recorded = [int(plain(value)) for value in current_round3[2:]]
        current_round3_expected = [round3_counts[s] for s in ("Passed", "Failed", "Pending", "N/A")] + [len(ids)]
        if current_round3_recorded != current_round3_expected:
            raise ValueError(
                f"Recorded current Round 3 statistics {current_round3_recorded} differ from source statuses {current_round3_expected}"
            )
    recorded = [int(plain(value)) for value in subtotal[2:]]
    expected = [historical_round1_counts[s] for s in ("Passed", "Failed", "Pending", "N/A")] + [len(ids) - len(POST_ROUND1_CASE_IDS)]
    if recorded != expected:
        raise ValueError(f"Recorded historical Round 1 statistics {recorded} differ from source statuses {expected}")
    current_cases = int(plain(current[-1]))
    if current_cases != len(ids):
        raise ValueError(f"Current inventory {current_cases} differs from case index {len(ids)}")
    round3_executed_recorded = [int(plain(value)) for value in round3_executed[2:]]
    round3_executed_expected = [round3_executed_counts[s] for s in ("Passed", "Failed", "Pending", "N/A")] + [
        sum(round3_executed_counts.values())
    ]
    if round3_executed_recorded != round3_executed_expected:
        raise ValueError(f"Recorded Round 3 executed statistics {round3_executed_recorded} differ from cases {round3_executed_expected}")
    round3_recorded = [int(plain(value)) for value in round3[2:]]
    round3_expected = [v29_round3_counts[s] for s in ("Passed", "Failed", "Pending", "N/A")] + [
        sum(v29_round3_counts.values())
    ]
    if round3_recorded != round3_expected:
        raise ValueError(f"Recorded V29 Round 3 statistics {round3_recorded} differ from cases {round3_expected}")
    v29_cases = {
        row[0]: row
        for group in cases.values()
        for _, row, _ in group
        if row[0] in V29_ROUND3_CASE_IDS
    }
    if set(v29_cases) != V29_ROUND3_CASE_IDS:
        raise ValueError(f"Missing V29 Round 3 cases: {V29_ROUND3_CASE_IDS - set(v29_cases)}")
    for case_id, row in v29_cases.items():
        if row[5] != "N/A" or row[8] != "N/A":
            raise ValueError(f"V29 case {case_id} must be N/A in Rounds 1 and 2")
    return cases, index, summaries, historical_round1_counts


def discard_stale_calculation_chain(book):
    extra_parts = {"xl/workbook.xml"}
    if "xl/calcChain.xml" not in book.package.parts:
        return extra_parts
    # The original chain includes cells now populated with literal metadata.
    # Retaining it makes Excel reject the file. It is an index, not formatting.
    del book.package.parts["xl/calcChain.xml"]
    rels = book.package.xml("xl/_rels/workbook.xml.rels")
    for rel in list(descendants(rels, "Relationship")):
        if rel.getAttribute("Type").endswith("/calcChain"):
            rel.parentNode.removeChild(rel)
    book.package.set_xml("xl/_rels/workbook.xml.rels", rels)
    types = book.package.xml("[Content_Types].xml")
    for item in list(descendants(types, "Override")):
        if item.getAttribute("PartName") == "/xl/calcChain.xml":
            item.parentNode.removeChild(item)
    book.package.set_xml("[Content_Types].xml", types)
    return extra_parts | {"xl/calcChain.xml", "xl/_rels/workbook.xml.rels", "[Content_Types].xml"}


def export(template, reports, output):
    report = reports / SOURCES[0]
    cases, index, summaries, historical_round1_counts = validate_cases(report)
    round3_executed_counts = Counter(
        row[11]
        for group in cases.values()
        for _, row, _ in group
        if row[11] in {"Passed", "Failed"}
    )
    v29_round3_counts = Counter(
        row[11]
        for group in cases.values()
        for _, row, _ in group
        if row[0] in V29_ROUND3_CASE_IDS and row[11] in STATUS
    )
    cover = key_values(report / "00-cover/cover.md")
    stats_meta = key_values(report / "02-test-statistics/test-statistics.md")
    index_meta = key_values(report / "01-test-cases/test-case-list.md")
    history = find_table(report / "00-cover/record-of-changes.md", "Effective Date")
    version = re.match(r"\d+\.\d+", cover["Version"])[0]
    non_empty_dates = [plain(r[0]) for r in history[1:] if plain(r[0])]
    date = non_empty_dates[-1] if non_empty_dates else cover.get("Issue Date", "")
    book, warnings = Spreadsheet(template), []
    # The template ships two feature sheets; clone Feature 2 until every Report 3
    # feature has one. Clones keep the original column widths, merges, validations
    # and style ids, so only the sheet name differs.
    while len(book.sheets) > len(FEATURE_SHEETS) + 3:
        book.remove_sheet(book.sheets[-1])
    while len(book.sheets) < len(FEATURE_SHEETS) + 3:
        book.duplicate_sheet("Feature 2", f"Feature {len(book.sheets) - 2}")
    for coord, value in {
        "B4": cover["Project Name"], "B5": cover["Project Code"],
        "F4": cover.get("Creator", "Not supplied"), "F5": date, "F6": version,
        "B6": cover.get("Document Code", "Not supplied"),
    }.items():
        book.put("Cover", coord, value)
    proto = book.row_template("Cover", 11)
    book.clear_rows("Cover", 11)
    for row_no, row in enumerate(history[1:], 11):
        book.clone_row("Cover", row_no, proto)
        for col, value in enumerate(row, 1):
            book.put("Cover", f"{chr(64 + col)}{row_no}", plain(value))
        if book.fit_height("Cover", row_no, row, [14, 9, 24, 7, 88, 50]):
            warnings.append(f"Cover history row {row_no} reaches Excel's row-height limit")
    book.dimensions("Cover", "F", len(history) + 9)
    set_col_widths(book, "Cover", {3: 24, 5: 56, 6: 68})
    for r_no in range(11, 11 + len(history) - 1):
        for col_ch in ("C", "E"):
            book.cell("Cover", f"{col_ch}{r_no}").setAttribute("s", "141")
    set_fit_to_page(book, "Cover", width=1, height=0)
    for coord, value in {"D3": cover["Project Name"], "D4": cover["Project Code"],
                         "D5": index_meta.get("Test environment", "Not supplied")}.items():
        book.put("Test Cases", coord, value)
        book.cell("Test Cases", coord).setAttribute("s", "42")
    set_col_widths(book, "Test Cases", {2: 7, 3: 32, 4: 13, 5: 42, 6: 38})
    set_fit_to_page(book, "Test Cases", width=1, height=0)
    book.fit_height("Test Cases", 5, [index_meta.get("Test environment", "")], [95])
    proto = book.row_template("Test Cases", 9)
    book.clear_rows("Test Cases", 9)
    for row_no, row in enumerate(index[1:], 9):
        book.clone_row("Test Cases", row_no, proto)
        for col, value in enumerate(row, 2):
            coord = f"{chr(64 + col)}{row_no}"
            if col == 4 and str(value).startswith("Feature "):
                book.put("Test Cases", coord, value, f"HYPERLINK(\"#'{value}'!A1\",\"{value}\")")
                book.cell("Test Cases", coord).setAttribute("t", "str")
                book.cell("Test Cases", coord).setAttribute("s", "101")
            else:
                book.put("Test Cases", coord, number(value))
                if col in (3, 5, 6):
                    book.cell("Test Cases", coord).setAttribute("s", "42")
        book.fit_height("Test Cases", row_no, row, [6, 30, 12, 39, 35])
    book.dimensions("Test Cases", "F", len(index) + 7)
    summary_counts = {}
    for sheet in FEATURE_SHEETS:
        proto_case, proto_bar = book.row_template(sheet, 12), book.row_template(sheet, 11)
        book.clear_rows(sheet, 11)
        set_col_widths(book, sheet, {8: 15, 11: 15, 14: 15})
        set_fit_to_page(book, sheet, width=1, height=0)
        book.put(sheet, "B2", summaries[sheet]["B2"])
        book.put(sheet, "B3", summaries[sheet]["B3"])
        row_no, current_fe = 11, None
        for feature, row, path in cases[sheet]:
            if feature != current_fe:
                book.clone_row(sheet, row_no, proto_bar)
                title = next(b.text for b in parse_markdown(path) if b.kind == "heading")
                book.put(sheet, f"A{row_no}", title)
                row_no += 1
                current_fe = feature
            book.clone_row(sheet, row_no, proto_case)
            for col, value in enumerate(row, 1):
                coord = f"{chr(64 + col)}{row_no}"
                book.put(sheet, coord, plain(value))
                if col in (2, 3, 4, 5):
                    book.cell(sheet, coord).setAttribute("s", "42")
            if book.fit_height(sheet, row_no, row, [16, 32, 32, 32, 26, 9, 11, 14, 9, 11, 14, 9, 11, 14, 28]):
                warnings.append(f"Case {row[0]} reaches Excel's row-height limit; review for clipping")
            row_no += 1
        # Repair counters only in generated output, retaining original grouping bars.
        book.put(sheet, "B4", len(cases[sheet]), "COUNTA(A12:A1000)")
        summary_counts[sheet] = []
        for round_no, status_col in enumerate(("F", "I", "L"), 6):
            source_index = {"F": 5, "I": 8, "L": 11}[status_col]
            counts = Counter(
                row[source_index]
                for _, row, _ in cases[sheet]
                if row[source_index] in STATUS
            )
            summary_counts[sheet].append(counts)
            for column, status in zip("BCDE", ("Passed", "Failed", "Pending", "N/A")):
                book.put(sheet, f"{column}{round_no}", counts[status],
                         f'COUNTIF(${status_col}$11:${status_col}$1000,{column}$5)')
        # The declared dimension must match the rows that actually exist. Claiming
        # row 12 on a sheet that ends at row 10 makes Excel treat the file as
        # damaged, so report the real last row.
        book.dimensions(sheet, "R", max(10, row_no - 1))
        # Extend only the status columns' dropdown to the new case range.
        # The template's sqref mixes several disjoint ranges (headers, sample
        # cells, data), so rewriting every range corrupts the validation and
        # Excel rejects the file.
        status_columns = "GHIJKLMN"
        for validation in descendants(book.sheet(sheet), "dataValidation"):
            sqref = validation.getAttribute("sqref")
            parts = []
            for part in sqref.split():
                match = re.fullmatch(r"([A-Z]+)(\d+):([A-Z]+)(\d+)", part)
                if match and match[1] == match[3] and match[1] in status_columns:
                    col = match[1]
                    parts.append(f"{col}11:{col}1000")
                else:
                    parts.append(part)
            validation.setAttribute("sqref", " ".join(parts))
    reviewer = cover.get("Reviewer/Approver", "").strip()
    header_cells = {
        "C3": cover["Project Name"], "C4": cover["Project Code"],
        "C5": cover.get("Document Code", "Not supplied"),
        "G3": cover.get("Creator", "Not supplied"), "G4": reviewer or "Not supplied in report sources",
        "H5": date, "C6": stats_meta.get("Test round", "Final Release — Round 3 (All 24 modules)"),
    }
    for coord, value in header_cells.items():
        book.put("Test Statistics", coord, value)
        if coord in ("C3", "C4", "C5", "C6"):
            book.cell("Test Statistics", coord).setAttribute("s", "42")
        elif coord in ("G3", "G4", "H5"):
            book.cell("Test Statistics", coord).setAttribute("s", "56")
    # Test Statistics layout for N modules: header row 10, module rows,
    # current/historical Round 1 subtotals, Round 3 totals/subset, spacer, coverage.
    module_proto = book.row_template("Test Statistics", 12)
    subtotal_proto = book.row_template("Test Statistics", 14)
    spacer = book.row_template("Test Statistics", BLANK_SPACER_ROW)
    coverage_proto = book.row_template("Test Statistics", 16)
    success_proto = book.row_template("Test Statistics", 17)
    book.clear_rows("Test Statistics", 11)
    first_module_row = 11
    last_module_row = first_module_row + len(FEATURE_SHEETS) - 1
    subtotal_row = last_module_row + 1
    historical_row = subtotal_row + 1
    round3_row = historical_row + 1
    v29_round3_row = round3_row + 1
    coverage_row = v29_round3_row + 2
    success_row = coverage_row + 1
    totals, total_cases = Counter(), 0
    set_col_widths(book, "Test Statistics", {3: 48, 8: 62})
    set_fit_to_page(book, "Test Statistics", width=1, height=0)
    book.fit_height("Test Statistics", 6, [header_cells["C6"]], [110])
    for offset, sheet in enumerate(FEATURE_SHEETS):
        stat_row = first_module_row + offset
        book.clone_row("Test Statistics", stat_row, module_proto)
        counts = summary_counts[sheet][2]
        totals.update(counts)
        total_cases += len(cases[sheet])
        book.put("Test Statistics", f"B{stat_row}", offset + 1)
        book.put("Test Statistics", f"C{stat_row}", summaries[sheet]["B2"], f"'{sheet}'!B2")
        book.cell("Test Statistics", f"C{stat_row}").setAttribute("t", "str")
        book.cell("Test Statistics", f"C{stat_row}").setAttribute("s", "42")
        for target_col, source_col, status in zip("DEFG", "BCDE", ("Passed", "Failed", "Pending", "N/A")):
            book.put("Test Statistics", f"{target_col}{stat_row}", counts[status], f"'{sheet}'!{source_col}8")
        book.put("Test Statistics", f"H{stat_row}", len(cases[sheet]), f"'{sheet}'!B4")
    book.clone_row("Test Statistics", subtotal_row, subtotal_proto)
    book.put("Test Statistics", f"C{subtotal_row}", "Sub total")
    book.clone_row("Test Statistics", historical_row, subtotal_proto)
    book.put("Test Statistics", f"C{historical_row}", "Historical Round 1")
    for column, status in zip("DEFG", ("Passed", "Failed", "Pending", "N/A")):
        book.put("Test Statistics", f"{column}{historical_row}", historical_round1_counts[status])
    book.put("Test Statistics", f"H{historical_row}", sum(historical_round1_counts.values()))
    book.clone_row("Test Statistics", round3_row, subtotal_proto)
    book.put("Test Statistics", f"C{round3_row}", "Round 3 executed")
    for column, status in zip("DEFG", ("Passed", "Failed", "Pending", "N/A")):
        book.put("Test Statistics", f"{column}{round3_row}", round3_executed_counts[status])
    book.put("Test Statistics", f"H{round3_row}", sum(round3_executed_counts.values()))
    book.clone_row("Test Statistics", v29_round3_row, subtotal_proto)
    book.put("Test Statistics", f"C{v29_round3_row}", "V29 Round 3")
    for column, status in zip("DEFG", ("Passed", "Failed", "Pending", "N/A")):
        book.put("Test Statistics", f"{column}{v29_round3_row}", v29_round3_counts[status])
    book.put("Test Statistics", f"H{v29_round3_row}", sum(v29_round3_counts.values()))
    # Keep the template's spacer immediately before the coverage rows.
    book.clone_row("Test Statistics", coverage_row - 1, spacer)
    book.clone_row("Test Statistics", coverage_row, coverage_proto)
    book.clone_row("Test Statistics", success_row, success_proto)
    for column, status in zip("DEFG", ("Passed", "Failed", "Pending", "N/A")):
        book.put("Test Statistics", f"{column}{subtotal_row}", totals[status],
                 f"SUM({column}{first_module_row}:{column}{last_module_row})")
    book.put("Test Statistics", f"H{subtotal_row}", total_cases,
             f"SUM(H{first_module_row}:H{last_module_row})")
    denominator = total_cases - totals["N/A"]
    for row, label, numerator, formula in (
        (coverage_row, "Test coverage", totals["Passed"] + totals["Failed"],
         f"(D{subtotal_row}+E{subtotal_row})*100/(H{subtotal_row}-G{subtotal_row})"),
        (success_row, "Test successful coverage", totals["Passed"],
         f"D{subtotal_row}*100/(H{subtotal_row}-G{subtotal_row})"),
    ):
        book.put("Test Statistics", f"C{row}", label)
        book.put("Test Statistics", f"E{row}", numerator * 100 / denominator if denominator else 0,
                 f'IFERROR({formula},0)')
        book.put("Test Statistics", f"F{row}", "%")
    # The sheet grew past the template's 18 rows; Excel refuses a file whose
    # declared dimension contradicts the rows it actually contains.
    book.dimensions("Test Statistics", "H", success_row)
    workbook = book.package.xml("xl/workbook.xml")
    calc = descendants(workbook, "calcPr")
    if calc:
        calc[0].setAttribute("fullCalcOnLoad", "1")
        calc[0].setAttribute("forceFullCalc", "1")
        book.package.set_xml("xl/workbook.xml", workbook)
    audit = book.save(output, discard_stale_calculation_chain(book))
    unresolved = [key for key, value in cover.items() if "Enter " in value or "confirm with" in value]
    warnings.extend(f"Unresolved source metadata: {key}" for key in unresolved)
    if not reviewer:
        warnings.append("Reviewer/Approver has no source value; not invented")
    return {**audit, "cases": total_cases, "round1": dict(totals),
            "case_ids": sorted(row[0] for group in cases.values() for _, row, _ in group),
            "warnings": warnings, "content_complete": True,
            "output_only_formula_repairs": ["count only case IDs", "round-specific status columns",
                                            "zero-denominator coverage guard", "cached calculated totals",
                                            "discard stale calculation chain"]}


if __name__ == "__main__":
    from export_common import run_single
    run_single("report5", TEMPLATE_NAME, SOURCES, export)
