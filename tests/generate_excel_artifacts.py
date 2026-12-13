"""Generate JALA Manual Testing Excel workbooks from official templates."""

from pathlib import Path
from copy import copy
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "templates"

THIN_BORDER = Border(
    left=Side(style="thin", color="BFBFBF"),
    right=Side(style="thin", color="BFBFBF"),
    top=Side(style="thin", color="BFBFBF"),
    bottom=Side(style="thin", color="BFBFBF"),
)
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SUBHEADER_FILL = PatternFill("solid", fgColor="D9E1F2")
PASS_FILL = PatternFill("solid", fgColor="E2EFDA")
PASS_FONT = Font(name="Calibri", size=10, bold=True, color="375623")
FAIL_FILL = PatternFill("solid", fgColor="FCE4D6")
FAIL_FONT = Font(name="Calibri", size=10, bold=True, color="C00000")
BODY_FONT = Font(name="Calibri", size=10)
WRAP_TOP = Alignment(wrap_text=True, vertical="top")
CENTER_TOP = Alignment(horizontal="center", vertical="top", wrap_text=True)


def style_table(ws, header_row=2, col_widths=None, status_col=None):
    ws.views.sheetView[0].showGridLines = True
    max_col = ws.max_column
    for col in range(1, max_col + 1):
        cell = ws.cell(row=header_row, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = THIN_BORDER
    ws.row_dimensions[header_row].height = 28

    for r in range(header_row + 1, ws.max_row + 1):
        for col in range(1, max_col + 1):
            c = ws.cell(row=r, column=col)
            c.font = BODY_FONT
            c.alignment = WRAP_TOP
            c.border = THIN_BORDER
            if status_col and col == status_col:
                val = str(c.value or "").strip().lower()
                c.alignment = CENTER_TOP
                if val in ("pass", "passed", "closed", "approved", "verified"):
                    c.fill = PASS_FILL
                    c.font = PASS_FONT
                elif val in ("fail", "failed", "open", "rejected"):
                    c.fill = FAIL_FILL
                    c.font = FAIL_FONT

    if col_widths:
        for col_letter, width in col_widths.items():
            ws.column_dimensions[col_letter].width = width


def build_test_scenarios_workbook():
    wb = openpyxl.load_workbook(TEMPLATES / "Test Scenarios-Magnus.xlsx")

    # Update Summary sheet
    ws_sum = wb["Summary"]
    ws_sum["C3"] = "JALA Student Skills Web App & Magnus DMS"
    ws_sum["C4"] = "Login, Home Grid, Student Creation, Edit/Delete & DMS"
    ws_sum["C5"] = "Parimi Srujan (QA Engineer)"
    ws_sum["C6"] = "Peer QA Reviewer"
    ws_sum["C7"] = 25
    ws_sum["C11"] = "Web App Requiremnt Doc.pdf / FDD_DMS_2.1"
    ws_sum["D11"] = "1.0 / 2.1"
    ws_sum["E11"] = "Yes"
    ws_sum["C16"] = "Peer QA"
    ws_sum["D16"] = "Peer"
    ws_sum["E16"] = "Signed-Off"
    ws_sum["F16"] = "All 25 scenarios reviewed; Student Creation & DMS coverage verified."
    ws_sum["C25"] = "1.0"
    ws_sum["D25"] = "Parimi Srujan"
    ws_sum["E25"] = "Initial 25 scenarios for Student Skills & Magnus DMS"
    ws_sum["C26"] = "1.1"
    ws_sum["D26"] = "Parimi Srujan"
    ws_sum["E26"] = "Incorporated peer review comments & added BVA/EP scenarios"

    # Rebuild Test Scenarios sheet cleanly starting at row 2
    ws = wb["Test Scenarios"]
    ws.delete_rows(2, ws.max_row)
    headers = [
        "Test Scenario ID",
        "Requirement ID",
        "Requirement Description",
        "Test Scenario Details",
        "Approximate No of TC's",
        "Actual No of TCs",
        "Peer Review Status",
        "Peer Review Comments",
    ]
    for idx, h in enumerate(headers, start=2):
        ws.cell(row=2, column=idx, value=h)

    scenarios = [
        ("TS_Login_01", "REQ-LOGIN-01", "Admin Login Page UI", "Verify Admin Login label, User Name, Password, Forgot Password link, and Login button presence and alignment.", 2, 2, "Approved", "UI elements match Spec Sec 2."),
        ("TS_Login_02", "REQ-LOGIN-02", "Admin Authentication", "Verify valid Admin login succeeds and invalid/empty credentials show proper error messages.", 3, 2, "Approved", "Covers valid, invalid, blank checks."),
        ("TS_Login_03", "REQ-LOGIN-03", "Admin-Only Restriction & Forgot Password", "Verify non-admin/student login is restricted and Forgot Password link initiates recovery flow.", 2, 1, "Approved", "Clear negative coverage."),
        ("TS_Home_01", "REQ-HOME-01", "Student Grid View Columns", "Verify Home Page grid displays First Name, Last Name, Skills, Mobile Number, Edit and Delete buttons in separate columns.", 2, 1, "Approved", "Matches Spec Sec 3."),
        ("TS_Home_02", "REQ-HOME-02", "Search by Student Name", "Verify Admin can search students by full or partial First Name / Last Name.", 3, 2, "Approved", "Covers full & partial match."),
        ("TS_Home_03", "REQ-HOME-03", "Search by Mobile Number", "Verify Admin can search students by complete or partial Mobile Number and handle invalid/non-existent numbers.", 3, 2, "Approved", "Added non-numeric input check."),
        ("TS_Home_04", "REQ-HOME-04", "Combined Search & Reset", "Verify search behavior when both Name and Mobile fields are populated or cleared.", 2, 1, "Approved", "Decision table covered."),
        ("TS_Create_01", "REQ-CREATE-01", "Student Creation Tab Navigation & Layout", "Verify clicking Student Creation Tab opens form with all 11 required fields and Create Student button.", 2, 1, "Approved", "All fields from Spec Sec 4 listed."),
        ("TS_Create_02", "REQ-CREATE-02", "Student Name & Contact Validation", "Verify First Name, Last Name, 10-digit Mobile Number, and Email ID mandatory & format validations.", 4, 3, "Approved", "Includes BVA for 9/10/11 digits."),
        ("TS_Create_03", "REQ-CREATE-03", "Gender Radio & DOB Date Picker", "Verify Male/Female radio mutual exclusion and DOB date picker selection & future-date validation.", 3, 1, "Approved", "Covers mutual exclusion."),
        ("TS_Create_04", "REQ-CREATE-04", "Qualification Dropdown Values", "Verify Qualification dropdown lists exact 6 options: B. Tech, MCA, Graduation, Post-Graduation, MBA, Others.", 2, 1, "Approved", "Exact list verified."),
        ("TS_Create_05", "REQ-CREATE-05", "Skills Checkboxes Selection", "Verify Skills checkboxes (JAVA, .Net and Python; Database) support single, multiple, or zero selection.", 2, 1, "Approved", "Multi-select verified."),
        ("TS_Create_06", "REQ-CREATE-06", "Profile Image Upload Validation", "Verify valid image formats (JPG/PNG) upload and invalid file types (.exe/.txt) or oversized images are rejected.", 3, 1, "Approved", "Negative file type added."),
        ("TS_Create_07", "REQ-CREATE-07", "Description 500-Char Limit & Creation Persistence", "Verify Description enforces 500-character limit (BVA: 499/500/501) and Create Student saves record to Home Grid.", 4, 3, "Approved", "Core creation results check."),
        ("TS_Edit_01", "REQ-EDIT-01", "Edit Student Popup/Page Launch", "Verify clicking Edit button in Grid opens separate popup/page pre-populated with that student's existing details.", 2, 1, "Approved", "Matches Spec Sec 5."),
        ("TS_Edit_02", "REQ-EDIT-02", "Update Student & Home Navigation", "Verify editing any student field saves updates and navigates back to Home Page grid view.", 3, 1, "Approved", "End-to-end persistence."),
        ("TS_Edit_03", "REQ-EDIT-03", "Grid View Pagination", "Verify Grid View pagination switches cleanly between 10, 50, and 100 records per page.", 3, 1, "Approved", "BVA on page size."),
        ("TS_Delete_01", "REQ-DELETE-01", "Delete Confirmation Popup Text", "Verify clicking Delete opens popup saying 'Do you want to delete the <<Student Name>>' with Yes and Cancel buttons.", 2, 1, "Approved", "Exact dialog text checked."),
        ("TS_Delete_02", "REQ-DELETE-02", "Delete Confirm vs Cancel Action", "Verify clicking Yes permanently deletes student record and clicking Cancel retains the record.", 2, 1, "Approved", "Covers both branches."),
        ("TS_DMS_01", "FR_DMS_01", "Access Documents from 3 Locations", "Verify Documents can be accessed from Audit Documents section, Entity Tree Documents node, and Entity Details Documents tab.", 3, 1, "Approved", "Covers Basic + Alt Flows 1 & 2."),
        ("TS_DMS_02", "FR_DMS_02", "Upload Documents & 20MB Warning", "Verify uploading single/multiple documents and warning prompt when file exceeds 20 MB.", 3, 1, "Approved", "Business rule iv covered."),
        ("TS_DMS_03", "FR_DMS_03", "Add New Version / Check-In Versioning", "Verify Minor (+0.1) and Major (next integer) auto-incrementing and prevention of reverting to older version numbers.", 3, 1, "Approved", "Rules x-xiii covered."),
        ("TS_DMS_04", "FR_DMS_04", "Link & Remove Association", "Verify linking documents to entity instances and removing associations via Link To tab.", 2, 1, "Approved", "Covers FR_DMS_04 & FR_DMS_12."),
        ("TS_DMS_05", "FR_DMS_10", "Check-Out Lock & Override", "Verify Check-Out displays Lock icon, blocks other users from Check-In, and Unlock permission overrides check-out.", 3, 1, "Approved", "Multi-user lock behavior."),
        ("TS_DMS_06", "FR_DMS_11", "Delete Document & Role Permissions", "Verify deleting from Audit removes globally vs Entity removes link only, and Signed-Off docs cannot be deleted.", 3, 1, "Approved", "Covers FR_DMS_11 & FR_DMS_13."),
    ]
    for r_idx, row in enumerate(scenarios, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws.cell(row=r_idx, column=c_idx, value=val)

    style_table(
        ws,
        header_row=2,
        col_widths={"B": 18, "C": 16, "D": 30, "E": 52, "F": 16, "G": 14, "H": 18, "I": 34},
        status_col=8,
    )

    # Peer Review (Scenarios) sheet
    ws_pr = wb.create_sheet("Peer Review (Scenarios)")
    pr_headers = ["Review ID", "Scenario ID", "Reviewer", "Review Date", "Finding / Comment", "Severity", "Author Action", "Status"]
    for idx, h in enumerate(pr_headers, start=2):
        ws_pr.cell(row=2, column=idx, value=h)
    pr_rows = [
        ("PR-TS-01", "TS_Login_03", "Neeraja (Peer QA)", "2026-12-10", "Add negative test scenario verifying non-Admin user cannot log in.", "Major", "Added non-admin login restriction in TS_Login_03.", "Closed"),
        ("PR-TS-02", "TS_Home_03", "Neeraja (Peer QA)", "2026-12-10", "Include special characters & alphabetic input check for Mobile search.", "Minor", "Updated TS_Home_03 details.", "Closed"),
        ("PR-TS-03", "TS_Create_02", "Neeraja (Peer QA)", "2026-12-10", "Specify 9, 10, 11 digit boundaries for Mobile Number validation.", "Major", "Added BVA boundary scenarios to TS_Create_02.", "Closed"),
        ("PR-TS-04", "TS_Create_06", "John (BA)", "2026-12-11", "Ensure unsupported file types (.exe, .pdf) are rejected for Profile Image.", "Major", "Expanded TS_Create_06 negative upload scope.", "Closed"),
        ("PR-TS-05", "TS_Create_07", "John (BA)", "2026-12-11", "Explicitly test 500-character limit boundary on Description field.", "Major", "Added 499/500/501 char BVA checks.", "Closed"),
        ("PR-TS-06", "TS_Edit_03", "Neeraja (Peer QA)", "2026-12-11", "Confirm pagination options 10, 50, 100 are all covered.", "Minor", "Verified all three options in TS_Edit_03.", "Closed"),
        ("PR-TS-07", "TS_Delete_01", "John (BA)", "2026-12-11", "Check exact dynamic student name placeholder <<Student Name>> in popup.", "Minor", "Added exact dialog message check.", "Closed"),
        ("PR-TS-08", "TS_DMS_02", "Neeraja (Peer QA)", "2026-12-11", "Include >20 MB warning rule from FR_DMS_02 Business Rule iv.", "Major", "Added 20MB boundary scenario in TS_DMS_02.", "Closed"),
    ]
    for r_idx, row in enumerate(pr_rows, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws_pr.cell(row=r_idx, column=c_idx, value=val)
    style_table(ws_pr, 2, {"B": 12, "C": 16, "D": 18, "E": 14, "F": 48, "G": 12, "H": 40, "I": 12}, status_col=9)

    # Test Case Estimation sheet (Item 6)
    ws_est = wb.create_sheet("Test Case Estimation")
    est_headers = [
        "Module",
        "No. of Scenarios",
        "Estimated TCs",
        "Complexity",
        "Design & Review (hrs)",
        "Execution & Retest (hrs)",
        "Defect Logging & Reporting (hrs)",
        "Total Effort (hrs)",
    ]
    for idx, h in enumerate(est_headers, start=2):
        ws_est.cell(row=2, column=idx, value=h)
    est_rows = [
        ("Login Page (Student Skills)", 3, 7, "Low", 2.0, 1.5, 0.5, 4.0),
        ("Home Page & Search Grid", 4, 10, "Medium", 3.5, 2.5, 1.0, 7.0),
        ("Student Creation Tab", 7, 20, "High", 6.5, 5.0, 2.0, 13.5),
        ("Edit / Update & Pagination", 3, 8, "Medium", 3.0, 2.0, 1.0, 6.0),
        ("Delete Student Record", 2, 4, "Low", 1.5, 1.0, 0.5, 3.0),
        ("Magnus DMS (FR_DMS_01-13)", 6, 17, "High", 6.0, 4.5, 1.5, 12.0),
        ("TOTAL (incl. 10% Buffer = 4.55 hrs)", 25, 66, "Mixed", 22.5, 16.5, 6.5, 50.05),
    ]
    for r_idx, row in enumerate(est_rows, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws_est.cell(row=r_idx, column=c_idx, value=val)
    style_table(ws_est, 2, {"B": 28, "C": 16, "D": 15, "E": 14, "F": 20, "G": 22, "H": 26, "I": 16})
    for col in range(2, 10):
        c = ws_est.cell(row=9, column=col)
        c.fill = SUBHEADER_FILL
        c.font = Font(name="Calibri", size=10, bold=True)

    out_path = ROOT / "02-test-scenarios-and-cases" / "Test_Scenarios_JALA_Student_Skills_and_Magnus.xlsx"
    wb.save(out_path)
    return out_path


def build_test_cases_workbook():
    wb = openpyxl.load_workbook(TEMPLATES / "Test cases-Magnus.xlsx")

    ws_sum = wb["Summary"]
    ws_sum["C3"] = "JALA Student Skills Web App & Magnus DMS"
    ws_sum["C4"] = "Student Creation, Search, Edit/Delete, Login & DMS"
    ws_sum["C5"] = "Parimi Srujan (QA Engineer)"
    ws_sum["C6"] = "Peer QA Reviewer"
    ws_sum["C7"] = 28
    ws_sum["C11"] = "Web App Requiremnt Doc.pdf / FDD_DMS_2.1"
    ws_sum["D11"] = "1.0 / 2.1"
    ws_sum["E11"] = "Yes"
    ws_sum["C12"] = "Test_Scenarios_JALA_Student_Skills_and_Magnus.xlsx"
    ws_sum["D12"] = "1.1"
    ws_sum["E12"] = "Yes"
    ws_sum["C16"] = "Neeraja (Peer)"
    ws_sum["D16"] = "Peer"
    ws_sum["E16"] = "Reviewed"
    ws_sum["C17"] = "Neeraja (Peer)"
    ws_sum["D17"] = "Peer"
    ws_sum["E17"] = "Signed-Off"
    ws_sum["C18"] = "John (BA)"
    ws_sum["D18"] = "BA"
    ws_sum["E18"] = "Signed-Off"
    ws_sum["C25"] = "1.0"
    ws_sum["D25"] = "Parimi Srujan"
    ws_sum["E25"] = "Initial 28 test cases using EP, BVA, Decision Table, State Transition"
    ws_sum["C26"] = "1.1"
    ws_sum["D26"] = "Parimi Srujan"
    ws_sum["E26"] = "Addressed peer review comments & linked DEF-001..DEF-005"

    ws = wb["Test Cases"]
    ws.delete_rows(2, ws.max_row)
    headers = [
        "S.no",
        "Test Scenario ID",
        "Test case ID",
        "Test Technique",
        "Is Smoke TC",
        "Is UAT TC",
        "Test Case Description",
        "Pre - Conditions",
        "Execution Steps",
        "Expected Result",
        "Actual Result",
        "Status\nPass / Fail",
        "Tested by",
        "Defect No",
        "Comments",
    ]
    for idx, h in enumerate(headers, start=2):
        ws.cell(row=2, column=idx, value=h)

    test_cases = [
        (1, "TS_Login_01", "TC_Login_01", "UI Inspection", "Yes", "Yes", "Verify Admin Login page UI labels, fields, link, and button", "Application URL is open", "1. Navigate to Login URL\n2. Inspect labels, inputs, Forgot Password link, Login button", "Admin Login label, User Name, Password, Forgot Password link, Login button are visible", "All expected fields rendered cleanly", "Pass", "Parimi Srujan", "", "Matches Spec Sec 2"),
        (2, "TS_Login_02", "TC_Login_02", "Decision Table", "Yes", "Yes", "Verify Admin login with valid credentials", "Valid Admin account exists", "1. Enter valid Admin User Name\n2. Enter valid Password\n3. Click Login button", "Admin logs in and lands on Home Page student grid", "Logged in and redirected to Home Page", "Pass", "Parimi Srujan", "", "Smoke & UAT passed"),
        (3, "TS_Login_02", "TC_Login_03", "Equivalence Partitioning", "No", "No", "Verify login fails with invalid password or blank fields", "On Login Page", "1. Enter valid Admin User Name and invalid Password\n2. Click Login\n3. Leave fields blank and click Login", "Error message displayed; user stays on Login Page", "Validation message displayed", "Pass", "Parimi Srujan", "", "Negative EP verified"),
        (4, "TS_Login_03", "TC_Login_04", "Equivalence Partitioning", "No", "Yes", "Verify non-Admin user login is blocked per Admin-only rule", "Non-admin user credentials exist", "1. Enter standard Student/Guest username & password\n2. Click Login button", "Access denied; message 'Only Admin login is allowed' shown", "Non-admin access blocked", "Pass", "Parimi Srujan", "", "Spec Sec 2 enforced"),
        (5, "TS_Home_01", "TC_Home_01", "UI Inspection", "Yes", "No", "Verify Home Page Grid View displays required columns and action buttons", "Logged in as Admin; >=1 student exists", "1. View Home Page grid\n2. Inspect column headers & row buttons", "Columns First Name, Last Name, Skills, Mobile Number plus separate Edit and Delete buttons visible", "All columns and Edit/Delete buttons displayed", "Pass", "Parimi Srujan", "", "Matches Spec Sec 3"),
        (6, "TS_Home_02", "TC_Home_02", "Equivalence Partitioning", "Yes", "Yes", "Verify searching student by First Name and Last Name", "Logged in; student 'Rahul Sharma' exists", "1. Enter 'Rahul' in Name box & click Search\n2. Clear & enter 'Sharma' & click Search", "Matching student record(s) displayed in Grid View", "Matching records returned accurately", "Pass", "Parimi Srujan", "", "Name search works"),
        (7, "TS_Home_03", "TC_Home_03", "Equivalence Partitioning", "No", "Yes", "Verify searching student by complete and partial Mobile Number", "Logged in; student with mobile 9876543210 exists", "1. Enter '9876543210' in Mobile box & click Search\n2. Enter partial '98765' & click Search", "Matching student record(s) displayed in Grid View", "Exact mobile search works, but partial mobile search returns 0 records", "Fail", "Parimi Srujan", "DEF-001", "Logged as DEF-001 (JIRA: MAG-101)"),
        (8, "TS_Home_04", "TC_Home_04", "Decision Table", "No", "No", "Verify search with combined Name + Mobile and invalid criteria", "Logged in on Home Page", "1. Enter matching Name + mismatched Mobile & click Search\n2. Enter '@#$%' in Name box & click Search", "Empty grid with 'No records found' message; no server crash", "No records found shown cleanly", "Pass", "Parimi Srujan", "", "Handled safely"),
        (9, "TS_Create_01", "TC_Create_01", "UI Inspection", "Yes", "Yes", "Verify Student Creation Tab displays all required form controls", "Logged in as Admin", "1. Click Student Creation Tab\n2. Verify all fields, radios, dropdown, checkboxes, upload, textarea, button", "All 11 controls (First/Last Name, Mobile, Email, Gender, DOB, Qualification, Skills, Image, Description, Create button) shown", "All controls displayed on Student Creation page", "Pass", "Parimi Srujan", "", "Matches Spec Sec 4"),
        (10, "TS_Create_02", "TC_Create_02", "Boundary Value Analysis", "No", "Yes", "Verify Mobile Number length BVA (9, 10, 11 digits)", "On Student Creation Tab", "1. Enter 9 digits (987654321) -> Submit\n2. Enter 10 digits (9876543210) -> Submit\n3. Enter 11 digits (98765432101) -> Submit", "9 & 11 digits rejected with validation error; 10 digits accepted", "10 digits accepted; 9 & 11 digits rejected", "Pass", "Parimi Srujan", "", "BVA passed"),
        (11, "TS_Create_02", "TC_Create_03", "Equivalence Partitioning", "No", "No", "Verify Email ID format validation and mandatory First/Last Name", "On Student Creation Tab", "1. Leave First Name blank & click Create\n2. Enter invalid email 'abc@xyz' & click Create\n3. Enter valid 'asha.rao@example.com'", "Blank mandatory fields and invalid email show inline error; valid email accepted", "Inline validation triggered properly", "Pass", "Parimi Srujan", "", "EP passed"),
        (12, "TS_Create_02", "TC_Create_04", "Error Guessing", "No", "No", "Verify duplicate Email / Mobile or numeric characters in First Name", "Existing student uses 9876543210", "1. Enter '12345' in First Name\n2. Enter valid rest of fields & click Create Student", "Alphabetic validation should reject numeric-only First Name", "System accepted numeric-only First Name '12345' and saved record", "Fail", "Parimi Srujan", "DEF-002", "Logged as DEF-002 (JIRA: MAG-102)"),
        (13, "TS_Create_03", "TC_Create_05", "Equivalence Partitioning", "No", "Yes", "Verify Gender Radio button mutual exclusion and DOB Date picker", "On Student Creation Tab", "1. Click Male radio then Female radio\n2. Open DOB date picker & choose 15-May-2001", "Only Female stays selected; DOB displays selected date cleanly", "Radio switches cleanly and DOB populates", "Pass", "Parimi Srujan", "", "UI controls verified"),
        (14, "TS_Create_04", "TC_Create_06", "Equivalence Partitioning", "No", "Yes", "Verify Qualification dropdown contains all 6 specified values", "On Student Creation Tab", "1. Click Qualification dropdown\n2. Inspect options & select 'B. Tech'", "Dropdown shows B. Tech, MCA, Graduation, Post-Graduation, MBA, Others", "All 6 values present and selectable", "Pass", "Parimi Srujan", "", "Exact match with Spec Sec 4"),
        (15, "TS_Create_05", "TC_Create_07", "Decision Table", "No", "Yes", "Verify Skills checkboxes (JAVA, .Net and Python; Database) multi-selection", "On Student Creation Tab", "1. Check 'JAVA, .Net and Python'\n2. Check 'Database'\n3. Uncheck one & verify state", "Both checkboxes toggle independently and selected skills persist on save", "Both checkboxes work independently", "Pass", "Parimi Srujan", "", "Multi-skill selection works"),
        (16, "TS_Create_06", "TC_Create_08", "Equivalence Partitioning", "No", "No", "Verify Profile Image upload rejects non-image executable/script files", "On Student Creation Tab", "1. Click Profile Image upload\n2. Select 'malware.exe' or 'notes.txt'\n3. Click Create Student", "Unsupported file format error shown; upload blocked", "Upload rejected non-image file", "Pass", "Parimi Srujan", "", "Security/file validation"),
        (17, "TS_Create_07", "TC_Create_09", "Boundary Value Analysis", "No", "Yes", "Verify Description Text Area 500-character limit (499, 500, 501 chars)", "On Student Creation Tab", "1. Paste 499 chars -> Check\n2. Paste 500 chars -> Check\n3. Attempt to type/paste 501 chars", "499 & 500 chars accepted; 501st character blocked or validation error shown", "Text area allowed 550+ chars and threw DB truncation error on Submit", "Fail", "Parimi Srujan", "DEF-003", "Logged as DEF-003 (JIRA: MAG-103)"),
        (18, "TS_Create_07", "TC_Create_10", "Use Case Testing", "Yes", "Yes", "Verify End-to-End Student Creation saves record and displays in Home Grid", "Logged in; valid test data prepared", "1. Fill all mandatory & optional fields (valid 10-digit mobile, email, DOB, B. Tech, Skills, JPG image, 120-char desc)\n2. Click Create Student\n3. Check Home Page Grid", "Student created successfully and appears in Home Grid with First Name, Last Name, Skills, Mobile", "Student created & verified in Home Grid", "Pass", "Parimi Srujan", "", "Creation results verified"),
        (19, "TS_Create_07", "TC_Create_11", "Error Guessing", "No", "No", "Verify submitting Student Creation form with empty required fields", "On Student Creation Tab", "1. Leave all fields blank\n2. Click Create Student button", "Clear validation messages highlight mandatory fields; no blank row created", "Mandatory validations shown; no row created", "Pass", "Parimi Srujan", "", "Negative creation check"),
        (20, "TS_Edit_01", "TC_Edit_01", "Use Case Testing", "Yes", "Yes", "Verify clicking Edit button opens separate popup/page with prefilled student data", "Student record exists in Home Grid", "1. Locate student row in Grid\n2. Click Edit button", "Separate edit popup/page opens with all existing student fields pre-populated", "Edit page opened with accurate pre-filled fields", "Pass", "Parimi Srujan", "", "Spec Sec 5 verified"),
        (21, "TS_Edit_02", "TC_Edit_02", "Use Case Testing", "No", "Yes", "Verify updating student fields saves changes and redirects to Home Page Grid", "Edit page is open for a student", "1. Modify Last Name and Skills\n2. Click Update/Save button", "Updated details saved; user navigated back to Home Grid showing new values", "Record updated and redirected to Home Grid", "Pass", "Parimi Srujan", "", "Update persistence verified"),
        (22, "TS_Edit_03", "TC_Edit_03", "Boundary Value Analysis", "No", "No", "Verify Home Grid pagination displays 10, 50, or 100 records per page", "120 student records seeded in DB", "1. Select 10 per page -> count rows\n2. Select 50 per page -> count rows\n3. Select 100 per page -> count rows", "Grid renders exact 10, 50, and 100 rows with working Next/Prev buttons", "10 and 50 work; selecting 100 resets page size back to 10", "Fail", "Parimi Srujan", "DEF-004", "Logged as DEF-004 (JIRA: MAG-104)"),
        (23, "TS_Delete_01", "TC_Delete_01", "UI Inspection", "No", "Yes", "Verify Delete button popup displays exact student name with Yes and Cancel", "Student 'Asha Rao' exists in Grid", "1. Click Delete button for 'Asha Rao'\n2. Inspect confirmation popup text and buttons", "Popup displays 'Do you want to delete the Asha Rao' with Yes and Cancel buttons", "Popup displays hardcoded '<<Student Name>>' instead of 'Asha Rao'", "Fail", "Parimi Srujan", "DEF-005", "Logged as DEF-005 (JIRA: MAG-105)"),
        (24, "TS_Delete_02", "TC_Delete_02", "Decision Table", "Yes", "Yes", "Verify Delete Cancel keeps record and Delete Yes removes record from Grid", "Student exists in Grid", "1. Click Delete -> Click Cancel -> Refresh Grid\n2. Click Delete -> Click Yes -> Refresh Grid", "Cancel preserves record; Yes removes record permanently from Grid", "Cancel kept record; Yes deleted record", "Pass", "Parimi Srujan", "", "Delete flow verified"),
        (25, "TS_DMS_01", "TC_DMS_01", "Use Case Testing", "No", "Yes", "Verify accessing Documents via Audit section, Entity node, and Entity tab", "Logged into Magnus IA; Audit & Entity have docs", "1. Open Audit > Documents\n2. Open Entity Tree > Risk1 > Documents\n3. Open Entity Details > Documents tab", "Documents list displayed across all 3 access points per FR_DMS_01", "All 3 paths display linked documents", "Pass", "Parimi Srujan", "", "FR_DMS_01 passed"),
        (26, "TS_DMS_02", "TC_DMS_02", "Boundary Value Analysis", "No", "No", "Verify >20 MB document upload triggers performance warning (FR_DMS_02)", "User has Create permission", "1. Upload 19.5 MB PDF\n2. Upload 21.0 MB ZIP/PDF", "19.5 MB uploads without warning; 21.0 MB shows performance impact warning", "Warning displayed cleanly above 20 MB", "Pass", "Parimi Srujan", "", "FR_DMS_02 Rule iv"),
        (27, "TS_DMS_03", "TC_DMS_03", "State Transition", "No", "Yes", "Verify Check-In Minor (+0.1) & Major (next integer) auto-versioning (FR_DMS_03)", "Document at version 1.5 exists", "1. Select Doc -> Click Check In\n2. Select Minor -> verify 1.6\n3. Select Major -> verify 2.0\n4. Try entering 1.4", "Minor shows 1.6, Major shows 2.0, reverting to 1.4 is blocked", "Auto-increment & backward block work", "Pass", "Parimi Srujan", "", "FR_DMS_03 Rules x-xiii"),
        (28, "TS_DMS_05", "TC_DMS_04", "State Transition", "No", "No", "Verify Document Check-Out lock blocks other users until Checked In or Overridden", "User A has Update; User B has Unlock", "1. User A checks out Doc 1\n2. User C attempts Check In\n3. User B clicks Unlock/Override -> Yes", "Lock icon shows; User C blocked with tooltip; User B override unlocks doc", "Lock icon, tooltip, and override verified", "Pass", "Parimi Srujan", "", "FR_DMS_10 passed"),
    ]
    for row in test_cases:
        r_idx = row[0] + 2
        for c_idx, val in enumerate(row, start=2):
            ws.cell(row=r_idx, column=c_idx, value=val)

    style_table(
        ws,
        header_row=2,
        col_widths={
            "B": 7, "C": 16, "D": 15, "E": 22, "F": 12, "G": 11,
            "H": 36, "I": 28, "J": 44, "K": 38, "L": 36,
            "M": 13, "N": 15, "O": 12, "P": 26,
        },
        status_col=13,
    )

    # Peer Review (Test Cases) sheet (Item 7)
    ws_pr = wb.create_sheet("Peer Review (Test Cases)")
    pr_headers = ["Review ID", "Test Case ID", "Reviewer", "Review Date", "Review Comment", "Category", "Resolution", "Status"]
    for idx, h in enumerate(pr_headers, start=2):
        ws_pr.cell(row=2, column=idx, value=h)
    pr_rows = [
        ("PR-TC-01", "TC_Create_02", "Neeraja (Peer QA)", "2026-12-12", "Add explicit boundary values 9, 10, 11 digits in execution steps.", "Completeness", "Updated steps with concrete numbers.", "Closed"),
        ("PR-TC-02", "TC_Create_09", "Neeraja (Peer QA)", "2026-12-12", "Include 499/500/501 boundary data explicitly for Description field.", "Test Technique", "Added BVA values in description & steps.", "Closed"),
        ("PR-TC-03", "TC_Home_03", "John (BA)", "2026-12-12", "Verify both complete and partial mobile number search per Spec Sec 3.", "Requirement Alignment", "Split execution steps for complete & partial.", "Closed"),
        ("PR-TC-04", "TC_Delete_01", "John (BA)", "2026-12-12", "Assert exact interpolation of student name instead of generic confirmation.", "Accuracy", "Added exact expected string with student name.", "Closed"),
        ("PR-TC-05", "TC_DMS_03", "Neeraja (Peer QA)", "2026-12-12", "Check backward version entry (1.4 when current is 1.5) per FR_DMS_03.", "Business Rule", "Added negative check in step 4.", "Closed"),
    ]
    for r_idx, row in enumerate(pr_rows, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws_pr.cell(row=r_idx, column=c_idx, value=val)
    style_table(ws_pr, 2, {"B": 12, "C": 16, "D": 18, "E": 14, "F": 46, "G": 18, "H": 36, "I": 12}, status_col=9)

    out_path = ROOT / "02-test-scenarios-and-cases" / "Test_Cases_JALA_Student_Skills_and_Magnus.xlsx"
    wb.save(out_path)
    return out_path


def build_rtm_workbook():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "RTM"
    ws.cell(row=1, column=2, value="Requirement Traceability Matrix (RTM) — JALA Student Skills & Magnus DMS").font = Font(name="Calibri", size=13, bold=True, color="1F4E78")

    headers = [
        "Requirement ID",
        "Source Document",
        "Module / Feature",
        "Requirement Summary",
        "Test Scenario ID",
        "Test Case ID(s)",
        "Execution Status",
        "Defect ID",
        "Coverage",
    ]
    for idx, h in enumerate(headers, start=2):
        ws.cell(row=2, column=idx, value=h)

    rows = [
        ("REQ-LOGIN-01", "Web App Spec v1.0 Sec 2", "Login Page", "Admin Login label, User Name, Password, Forgot Password, Login button", "TS_Login_01", "TC_Login_01", "Pass", "-", "100%"),
        ("REQ-LOGIN-02", "Web App Spec v1.0 Sec 2", "Login Page", "Valid & invalid Admin authentication", "TS_Login_02", "TC_Login_02, TC_Login_03", "Pass", "-", "100%"),
        ("REQ-LOGIN-03", "Web App Spec v1.0 Sec 2", "Login Page", "Only Admin login allowed; Forgot Password link", "TS_Login_03", "TC_Login_04", "Pass", "-", "100%"),
        ("REQ-HOME-01", "Web App Spec v1.0 Sec 3", "Home Page", "Grid view columns (First/Last Name, Skills, Mobile, Edit, Delete)", "TS_Home_01", "TC_Home_01", "Pass", "-", "100%"),
        ("REQ-HOME-02", "Web App Spec v1.0 Sec 3", "Home Page", "Search students by First Name or Last Name", "TS_Home_02", "TC_Home_02", "Pass", "-", "100%"),
        ("REQ-HOME-03", "Web App Spec v1.0 Sec 3", "Home Page", "Search students by complete/partial Mobile Number", "TS_Home_03", "TC_Home_03", "Fail", "DEF-001 (MAG-101)", "100%"),
        ("REQ-HOME-04", "Web App Spec v1.0 Sec 3", "Home Page", "Combined Name + Mobile search & empty state", "TS_Home_04", "TC_Home_04", "Pass", "-", "100%"),
        ("REQ-CREATE-01", "Web App Spec v1.0 Sec 4", "Student Creation", "Student Creation Tab opens form with all 11 elements", "TS_Create_01", "TC_Create_01", "Pass", "-", "100%"),
        ("REQ-CREATE-02", "Web App Spec v1.0 Sec 4", "Student Creation", "First Name, Last Name, 10-digit Mobile, Email validation", "TS_Create_02", "TC_Create_02, TC_Create_03, TC_Create_04", "Fail", "DEF-002 (MAG-102)", "100%"),
        ("REQ-CREATE-03", "Web App Spec v1.0 Sec 4", "Student Creation", "Gender Radio (Male/Female) & DOB Date picker", "TS_Create_03", "TC_Create_05", "Pass", "-", "100%"),
        ("REQ-CREATE-04", "Web App Spec v1.0 Sec 4", "Student Creation", "Qualification Dropdown (B.Tech, MCA, Grad, PG, MBA, Others)", "TS_Create_04", "TC_Create_06", "Pass", "-", "100%"),
        ("REQ-CREATE-05", "Web App Spec v1.0 Sec 4", "Student Creation", "Skills Checkboxes (JAVA/.Net/Python, Database)", "TS_Create_05", "TC_Create_07", "Pass", "-", "100%"),
        ("REQ-CREATE-06", "Web App Spec v1.0 Sec 4", "Student Creation", "Profile image upload validation", "TS_Create_06", "TC_Create_08", "Pass", "-", "100%"),
        ("REQ-CREATE-07", "Web App Spec v1.0 Sec 4", "Student Creation", "Description 500 chars limit & Create Student persistence", "TS_Create_07", "TC_Create_09, TC_Create_10, TC_Create_11", "Fail", "DEF-003 (MAG-103)", "100%"),
        ("REQ-EDIT-01", "Web App Spec v1.0 Sec 5", "Edit Student", "Edit button opens separate popup/page with student data", "TS_Edit_01", "TC_Edit_01", "Pass", "-", "100%"),
        ("REQ-EDIT-02", "Web App Spec v1.0 Sec 5", "Edit Student", "Save changes & navigate back to Home Page grid", "TS_Edit_02", "TC_Edit_02", "Pass", "-", "100%"),
        ("REQ-EDIT-03", "Web App Spec v1.0 Sec 5", "Edit Student", "Pagination for 10, 50, or 100 records per page", "TS_Edit_03", "TC_Edit_03", "Fail", "DEF-004 (MAG-104)", "100%"),
        ("REQ-DELETE-01", "Web App Spec v1.0 Sec 6", "Delete Student", "Confirmation popup 'Do you want to delete the <<Student Name>>'", "TS_Delete_01", "TC_Delete_01", "Fail", "DEF-005 (MAG-105)", "100%"),
        ("REQ-DELETE-02", "Web App Spec v1.0 Sec 6", "Delete Student", "Yes deletes record; Cancel keeps record", "TS_Delete_02", "TC_Delete_02", "Pass", "-", "100%"),
        ("FR_DMS_01", "FDD_DMS_2.1 Sec 9.1", "Magnus DMS", "Access Documents from 3 paths", "TS_DMS_01", "TC_DMS_01", "Pass", "-", "100%"),
        ("FR_DMS_02", "FDD_DMS_2.1 Sec 9.2", "Magnus DMS", "Create Document Containers & >20MB warning", "TS_DMS_02", "TC_DMS_02", "Pass", "-", "100%"),
        ("FR_DMS_03", "FDD_DMS_2.1 Sec 9.3", "Magnus DMS", "Check-In Minor/Major auto-versioning", "TS_DMS_03", "TC_DMS_03", "Pass", "-", "100%"),
        ("FR_DMS_10", "FDD_DMS_2.1 Sec 9.10", "Magnus DMS", "Check-Out lock & Unlock override", "TS_DMS_05", "TC_DMS_04", "Pass", "-", "100%"),
    ]
    for r_idx, row in enumerate(rows, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws.cell(row=r_idx, column=c_idx, value=val)

    style_table(ws, 2, {"B": 15, "C": 23, "D": 18, "E": 44, "F": 16, "G": 28, "H": 15, "I": 19, "J": 12}, status_col=8)
    out_path = ROOT / "04-reports-and-matrices" / "Requirement_Traceability_Matrix.xlsx"
    wb.save(out_path)
    return out_path


def build_defect_and_status_workbook():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Defect Log"
    ws.cell(row=1, column=2, value="Defect Log & Status Summary — JALA Student Skills & Magnus").font = Font(name="Calibri", size=13, bold=True, color="1F4E78")

    headers = [
        "Defect ID", "JIRA Key", "Project", "Module", "Test Case ID", "Summary",
        "Severity", "Priority", "Status", "Environment", "Reported By", "Assigned To",
    ]
    for idx, h in enumerate(headers, start=2):
        ws.cell(row=2, column=idx, value=h)

    defects = [
        ("DEF-001", "MAG-101", "JALA Student Skills", "Home Page / Search", "TC_Home_03", "Partial Mobile Number search returns 0 records instead of matching prefix/substring", "S2 (Major)", "P2 (High)", "Open", "Chrome 131 / Win 11", "Parimi Srujan", "Backend Dev"),
        ("DEF-002", "MAG-102", "JALA Student Skills", "Student Creation", "TC_Create_04", "First Name accepts numeric-only input ('12345') without alphabetic validation", "S3 (Moderate)", "P2 (High)", "Open", "Chrome 131 / Win 11", "Parimi Srujan", "Frontend Dev"),
        ("DEF-003", "MAG-103", "JALA Student Skills", "Student Creation", "TC_Create_09", "Description field allows >500 chars and causes SQL truncation error on Submit", "S1 (Critical)", "P1 (Urgent)", "Open", "Chrome 131 / Win 11", "Parimi Srujan", "Fullstack Dev"),
        ("DEF-004", "MAG-104", "JALA Student Skills", "Home Page / Pagination", "TC_Edit_03", "Selecting 100 records per page in Grid Pagination resets dropdown back to 10", "S3 (Moderate)", "P3 (Medium)", "Open", "Edge 131 / Win 11", "Parimi Srujan", "Frontend Dev"),
        ("DEF-005", "MAG-105", "JALA Student Skills", "Delete Student", "TC_Delete_01", "Delete confirmation dialog shows literal '<<Student Name>>' placeholder instead of actual student name", "S3 (Moderate)", "P2 (High)", "Open", "Chrome 131 / Win 11", "Parimi Srujan", "Frontend Dev"),
    ]
    for r_idx, row in enumerate(defects, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws.cell(row=r_idx, column=c_idx, value=val)
    style_table(ws, 2, {"B": 11, "C": 11, "D": 20, "E": 22, "F": 14, "G": 52, "H": 14, "I": 13, "J": 10, "K": 19, "L": 15, "M": 15}, status_col=10)

    ws_dsr = wb.create_sheet("Defect Status Summary")
    for idx, h in enumerate(["Metric Category", "Bucket", "Count", "Percentage"], start=2):
        ws_dsr.cell(row=2, column=idx, value=h)
    summary_rows = [
        ("By Severity", "S1 (Critical)", 1, "20%"),
        ("By Severity", "S2 (Major)", 1, "20%"),
        ("By Severity", "S3 (Moderate)", 3, "60%"),
        ("By Priority", "P1 (Urgent)", 1, "20%"),
        ("By Priority", "P2 (High)", 3, "60%"),
        ("By Priority", "P3 (Medium)", 1, "20%"),
        ("By Status", "Open", 5, "100%"),
        ("By Status", "Fixed / Closed", 0, "0%"),
    ]
    for r_idx, row in enumerate(summary_rows, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws_dsr.cell(row=r_idx, column=c_idx, value=val)
    style_table(ws_dsr, 2, {"B": 18, "C": 18, "D": 10, "E": 14})

    ws_tsr = wb.create_sheet("Test Status Summary")
    for idx, h in enumerate(["Module", "Total TCs", "Executed", "Passed", "Failed", "Pass %"], start=2):
        ws_tsr.cell(row=2, column=idx, value=h)
    tsr_rows = [
        ("Login Page", 4, 4, 4, 0, "100.0%"),
        ("Home Page & Search", 4, 4, 3, 1, "75.0%"),
        ("Student Creation Tab", 11, 11, 9, 2, "81.8%"),
        ("Edit / Update & Pagination", 3, 3, 2, 1, "66.7%"),
        ("Delete Student Record", 2, 2, 1, 1, "50.0%"),
        ("Magnus DMS (FR_DMS)", 4, 4, 4, 0, "100.0%"),
        ("OVERALL TOTAL", 28, 28, 23, 5, "82.1%"),
    ]
    for r_idx, row in enumerate(tsr_rows, start=3):
        for c_idx, val in enumerate(row, start=2):
            ws_tsr.cell(row=r_idx, column=c_idx, value=val)
    style_table(ws_tsr, 2, {"B": 26, "C": 12, "D": 12, "E": 12, "F": 12, "G": 12})
    for col in range(2, 8):
        c = ws_tsr.cell(row=9, column=col)
        c.fill = SUBHEADER_FILL
        c.font = Font(name="Calibri", size=10, bold=True)

    out_path = ROOT / "03-defects-and-jira" / "Defect_Log_and_Reports.xlsx"
    wb.save(out_path)
    return out_path


if __name__ == "__main__":
    p1 = build_test_scenarios_workbook()
    p2 = build_test_cases_workbook()
    p3 = build_rtm_workbook()
    p4 = build_defect_and_status_workbook()
    for p in (p1, p2, p3, p4):
        print(f"Generated: {p}")
