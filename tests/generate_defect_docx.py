"""Generate 5 Defects in JALA Defect Template (.docx) and Markdown."""

from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent

DEFECTS = [
    {
        "id": "DEF-001",
        "jira": "MAG-101",
        "project": "JALA Student Skills (Magnus)",
        "summary": "Partial Mobile Number search returns 0 records on Home Page grid",
        "severity": "S2 (Major)",
        "priority": "P2 (High)",
        "version": "1.0.0",
        "component": "Home Page / Student Search",
        "environment": "Chrome 131 / Windows 11",
        "tc_id": "TC_Home_03",
        "description": "Verify that Admin can search students on the Home Page using complete or partial Mobile Number.",
        "steps": [
            "1. Login to JALA Student Skills Web Application as Admin.",
            "2. Confirm student 'Rahul Sharma' with Mobile '9876543210' appears in Grid View.",
            "3. Enter partial mobile '98765' in the Mobile Number search text box.",
            "4. Click the Search button.",
        ],
        "expected": "Grid View should display matching student records whose Mobile Number contains or starts with '98765'.",
        "actual": "Grid View displays 'No records found' when a partial mobile number is searched; only exact 10-digit match works.",
    },
    {
        "id": "DEF-002",
        "jira": "MAG-102",
        "project": "JALA Student Skills (Magnus)",
        "summary": "First Name field accepts numeric-only input ('12345') during Student Creation",
        "severity": "S3 (Moderate)",
        "priority": "P2 (High)",
        "version": "1.0.0",
        "component": "Student Creation Tab",
        "environment": "Chrome 131 / Windows 11",
        "tc_id": "TC_Create_04",
        "description": "Verify First Name and Last Name fields enforce alphabetic character validation on the Student Creation Tab.",
        "steps": [
            "1. Login as Admin and click the Student Creation Tab.",
            "2. Enter '12345' in First Name and 'Rao' in Last Name.",
            "3. Fill valid Mobile (9876543211), Email (test@example.com), Gender, DOB, Qualification, Skills.",
            "4. Click Create Student button.",
        ],
        "expected": "System should reject numeric-only First Name with inline validation 'First Name must contain alphabetic characters'.",
        "actual": "System accepts '12345' as First Name and saves the invalid student record into the Grid View.",
    },
    {
        "id": "DEF-003",
        "jira": "MAG-103",
        "project": "JALA Student Skills (Magnus)",
        "summary": "Description field allows >500 characters and throws SQL truncation error on Submit",
        "severity": "S1 (Critical)",
        "priority": "P1 (Urgent)",
        "version": "1.0.0",
        "component": "Student Creation Tab",
        "environment": "Chrome 131 / Windows 11",
        "tc_id": "TC_Create_09",
        "description": "Verify Description Text Area enforces the 500 characters limit specified in Functional Spec Sec 4.",
        "steps": [
            "1. Login as Admin and open the Student Creation Tab.",
            "2. Fill all mandatory fields with valid values.",
            "3. Paste a 550-character string into the Description Text Area.",
            "4. Click Create Student button.",
        ],
        "expected": "Text Area should stop input at 500 characters (maxlength=500) or show a friendly validation warning before submission.",
        "actual": "Text Area accepts 550+ characters and fails on submit with an unhandled SQL Server 'String or binary data would be truncated' error.",
    },
    {
        "id": "DEF-004",
        "jira": "MAG-104",
        "project": "JALA Student Skills (Magnus)",
        "summary": "Selecting 100 records per page in Grid Pagination resets page size back to 10",
        "severity": "S3 (Moderate)",
        "priority": "P3 (Medium)",
        "version": "1.0.0",
        "component": "Home Page / Pagination",
        "environment": "Edge 131 / Windows 11",
        "tc_id": "TC_Edit_03",
        "description": "Verify Home Page Grid View pagination displays 10, 50, or 100 student records per page per Spec Sec 5.",
        "steps": [
            "1. Login as Admin with 120 student records seeded in database.",
            "2. On Home Page Grid View, change Pagination dropdown from 10 to 50 (works).",
            "3. Change Pagination dropdown from 50 to 100.",
        ],
        "expected": "Grid View should display 100 student records on page 1 and 20 records on page 2.",
        "actual": "Dropdown resets to 10 records per page and grid reloads only 10 rows.",
    },
    {
        "id": "DEF-005",
        "jira": "MAG-105",
        "project": "JALA Student Skills (Magnus)",
        "summary": "Delete confirmation popup displays literal '<<Student Name>>' placeholder",
        "severity": "S3 (Moderate)",
        "priority": "P2 (High)",
        "version": "1.0.0",
        "component": "Delete Student Record",
        "environment": "Chrome 131 / Windows 11",
        "tc_id": "TC_Delete_01",
        "description": "Verify Delete confirmation popup dynamically inserts the selected student's name per Spec Sec 6.",
        "steps": [
            "1. Login as Admin and locate student 'Asha Rao' in the Home Page Grid View.",
            "2. Click the Delete button in Asha Rao's row.",
            "3. Read the confirmation dialog message.",
        ],
        "expected": "Popup dialog should display: 'Do you want to delete the Asha Rao' with Yes and Cancel buttons.",
        "actual": "Popup dialog displays literal placeholder text: 'Do you want to delete the <<Student Name>>' instead of 'Asha Rao'.",
    },
]


def add_kv(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r1 = p.add_run(f"{label:<20}: ")
    r1.bold = True
    r1.font.name = "Calibri"
    r1.font.size = Pt(11)
    r2 = p.add_run(value)
    r2.font.name = "Calibri"
    r2.font.size = Pt(11)


def main():
    doc = Document()
    title = doc.add_heading("JALA Manual Testing — 5 Defects (Defect Template)", level=1)
    title.runs[0].font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)

    md_lines = ["# 5 Defects in JALA Defect Template\n"]

    for idx, d in enumerate(DEFECTS, start=1):
        h = doc.add_heading(f"{d['id']} ({d['jira']}) — {d['summary']}", level=2)
        h.runs[0].font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

        add_kv(doc, "Project", d["project"])
        add_kv(doc, "Summary", d["summary"])
        add_kv(doc, "Severity", d["severity"])
        add_kv(doc, "Priority", d["priority"])
        add_kv(doc, "Version No", d["version"])
        add_kv(doc, "Components/Module", d["component"])
        add_kv(doc, "Environment", d["environment"])
        add_kv(doc, "Test Case ID", d["tc_id"])
        add_kv(doc, "Description", d["description"])

        p_steps = doc.add_paragraph()
        p_steps.paragraph_format.space_after = Pt(2)
        r = p_steps.add_run("Test Steps          :")
        r.bold = True
        for step in d["steps"]:
            sp = doc.add_paragraph(f"    {step}")
            sp.paragraph_format.space_after = Pt(1)

        add_kv(doc, "Expected Result", d["expected"])
        add_kv(doc, "Actual Result", d["actual"])
        doc.add_paragraph("Please find the attached screenshot / execution log for defect details.")
        if idx < len(DEFECTS):
            doc.add_page_break()

        md_lines.extend([
            f"## {d['id']} (`{d['jira']}`) — {d['summary']}",
            f"- **Project**: {d['project']}",
            f"- **Severity / Priority**: {d['severity']} / {d['priority']}",
            f"- **Version No**: {d['version']}",
            f"- **Components/Module**: {d['component']}",
            f"- **Environment**: {d['environment']}",
            f"- **Test Case ID**: `{d['tc_id']}`",
            f"- **Description**: {d['description']}",
            "- **Test Steps**:",
            *[f"  - {s}" for s in d["steps"]],
            f"- **Expected Result**: {d['expected']}",
            f"- **Actual Result**: {d['actual']}",
            "",
        ])

    docx_path = ROOT / "03-defects-and-jira" / "5_Defects_in_JALA_Defect_Template.docx"
    md_path = ROOT / "03-defects-and-jira" / "5_Defects_in_JALA_Defect_Template.md"
    doc.save(docx_path)
    md_path.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"Generated: {docx_path}")
    print(f"Generated: {md_path}")


if __name__ == "__main__":
    main()
