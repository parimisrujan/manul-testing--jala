"""Automated verification of all JALA Manual Testing deliverables."""

import csv
from pathlib import Path
import openpyxl
from docx import Document

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "docs/jala_manual_testing_guide.html",
    "01-documentation-and-theory/01_FDD_SRS_FRS_and_Artifacts.md",
    "01-documentation-and-theory/02_SDLC_STLC_Agile_Roles_TestingTypes.md",
    "02-test-scenarios-and-cases/Test_Scenarios_JALA_Student_Skills_and_Magnus.xlsx",
    "02-test-scenarios-and-cases/Test_Cases_JALA_Student_Skills_and_Magnus.xlsx",
    "03-defects-and-jira/5_Defects_in_JALA_Defect_Template.docx",
    "03-defects-and-jira/5_Defects_in_JALA_Defect_Template.md",
    "03-defects-and-jira/JIRA_Import_5_Defects.csv",
    "03-defects-and-jira/JIRA_Defect_Logging_Guide.md",
    "03-defects-and-jira/Defect_Log_and_Reports.xlsx",
    "04-reports-and-matrices/Requirement_Traceability_Matrix.xlsx",
    "04-reports-and-matrices/Daily_Weekly_Defect_Test_Status_Reports.md",
    "04-reports-and-matrices/DSR_Email_Body.md",
    "05-plans-and-meetings/Test_Plan_and_Test_Strategy.md",
    "05-plans-and-meetings/Minutes_of_Meeting.md",
    "06-object-and-app-testing/Object_and_System_Test_Cases.md",
]


def main():
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size > 0, f"Missing or empty: {rel}"

    # 1. Verify Test Scenarios workbook
    wb_ts = openpyxl.load_workbook(ROOT / "02-test-scenarios-and-cases/Test_Scenarios_JALA_Student_Skills_and_Magnus.xlsx")
    assert set(["Summary", "Test Scenarios", "Peer Review (Scenarios)", "Test Case Estimation"]).issubset(wb_ts.sheetnames)
    ws_ts = wb_ts["Test Scenarios"]
    ts_rows = [ws_ts.cell(r, 2).value for r in range(3, ws_ts.max_row + 1) if ws_ts.cell(r, 2).value]
    assert len(ts_rows) == 25, f"Expected 25 scenarios, got {len(ts_rows)}"

    # 2. Verify Test Cases workbook
    wb_tc = openpyxl.load_workbook(ROOT / "02-test-scenarios-and-cases/Test_Cases_JALA_Student_Skills_and_Magnus.xlsx")
    assert set(["Summary", "Test Cases", "Peer Review (Test Cases)"]).issubset(wb_tc.sheetnames)
    ws_tc = wb_tc["Test Cases"]
    statuses = [ws_tc.cell(r, 13).value for r in range(3, ws_tc.max_row + 1) if ws_tc.cell(r, 4).value]
    assert len(statuses) == 28, f"Expected 28 test cases, got {len(statuses)}"
    assert statuses.count("Pass") == 23 and statuses.count("Fail") == 5, f"Unexpected counts: {statuses}"

    # 3. Verify RTM
    wb_rtm = openpyxl.load_workbook(ROOT / "04-reports-and-matrices/Requirement_Traceability_Matrix.xlsx")
    ws_rtm = wb_rtm["RTM"]
    rtm_rows = [ws_rtm.cell(r, 2).value for r in range(3, ws_rtm.max_row + 1) if ws_rtm.cell(r, 2).value]
    assert len(rtm_rows) == 23, f"Expected 23 RTM rows, got {len(rtm_rows)}"

    # 4. Verify Defect Log & JIRA CSV
    wb_def = openpyxl.load_workbook(ROOT / "03-defects-and-jira/Defect_Log_and_Reports.xlsx")
    ws_def = wb_def["Defect Log"]
    def_ids = [ws_def.cell(r, 2).value for r in range(3, ws_def.max_row + 1) if ws_def.cell(r, 2).value]
    assert def_ids == ["DEF-001", "DEF-002", "DEF-003", "DEF-004", "DEF-005"], f"Unexpected defects: {def_ids}"

    with (ROOT / "03-defects-and-jira/JIRA_Import_5_Defects.csv").open(encoding="utf-8") as f:
        jira_rows = list(csv.DictReader(f))
    assert len(jira_rows) == 5, f"Expected 5 JIRA CSV rows, got {len(jira_rows)}"

    doc = Document(ROOT / "03-defects-and-jira/5_Defects_in_JALA_Defect_Template.docx")
    full_text = "\n".join(p.text for p in doc.paragraphs)
    for d in def_ids:
        assert d in full_text, f"{d} missing from DOCX"

    print(f"ALL CHECKS PASSED: {len(REQUIRED_FILES)} files, {len(ts_rows)} scenarios, {len(statuses)} test cases (23 Pass / 5 Fail), {len(rtm_rows)} RTM reqs, {len(def_ids)} defects.")


if __name__ == "__main__":
    main()
