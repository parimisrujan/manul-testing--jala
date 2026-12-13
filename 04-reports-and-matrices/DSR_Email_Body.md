Subject: JALA Manual Testing Assignment — DSR, Test Status, Defect Report & Artifacts (Parimi Srujan)

Hi Lead / Manager,

Please find below the **Daily & Weekly Manual Testing Status Report** for the **JALA Technologies Student Skills Web Application & Magnus DMS** assignment.

### 1. Execution Summary
- **Total Test Scenarios**: 25 (Peer Reviewed & Signed Off)
- **Total Test Cases Executed**: 28 / 28 (100%)
- **Passed**: 23 (82.1%)
- **Failed**: 5 (17.9%)
- **Blocked**: 0
- **Requirement Traceability Coverage**: 100% (23/23 Requirements mapped)

### 2. Student Creation & Core Module Highlights ("Creation Results")
- Verified all 11 Student Creation Tab controls (First/Last Name, Mobile, Email, Gender radio, DOB date picker, 6-option Qualification dropdown, JAVA/.Net/Python & Database checkboxes, Profile image upload, Description, Create Student button).
- End-to-end valid Student Creation (`TC_Create_10`) passed and persists cleanly to the Home Grid.
- Boundary & negative testing uncovered 2 Student Creation defects (`MAG-102` numeric First Name acceptance, `MAG-103` Description >500 chars SQL truncation).

### 3. Open Defects Summary (5 Defects — Template & JIRA CSV Ready)
- **MAG-103 (DEF-003) [S1/P1]**: Description >500 chars triggers SQL truncation error on Submit (`TC_Create_09`)
- **MAG-101 (DEF-001) [S2/P2]**: Partial Mobile Number search returns 0 records (`TC_Home_03`)
- **MAG-102 (DEF-002) [S3/P2]**: First Name accepts numeric-only input (`12345`) (`TC_Create_04`)
- **MAG-105 (DEF-005) [S3/P2]**: Delete popup shows literal `<<Student Name>>` placeholder (`TC_Delete_01`)
- **MAG-104 (DEF-004) [S3/P3]**: Grid Pagination `100` resets back to `10` (`TC_Edit_03`)

### 4. Repository & Attachments
- **GitHub Repository**: https://github.com/parimisrujan/manul-testing--jala.git
- Attached / included in repository:
  - Test Scenarios & Estimation (`Test_Scenarios_JALA_Student_Skills_and_Magnus.xlsx`)
  - Test Cases & Peer Review (`Test_Cases_JALA_Student_Skills_and_Magnus.xlsx`)
  - 5 Defects in JALA Template (`5_Defects_in_JALA_Defect_Template.docx`) & JIRA CSV (`JIRA_Import_5_Defects.csv`)
  - Requirement Traceability Matrix (`Requirement_Traceability_Matrix.xlsx`)
  - Test Plan, Strategy, MoM, DSR/WSR, and Object Test Cases (Pen, Water Bottle, Moon, Metro Card, Amazon Payment Gateway)

Best regards,
Parimi Srujan
QA Engineer
