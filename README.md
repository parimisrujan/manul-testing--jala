# JALA Technologies — Manual Testing Assessment

Complete manual testing deliverable package covering all **21 JALA Manual Testing Assignment items** (`Manual Testing.pdf`), built using the official JALA templates (`Test Scenarios-Magnus.xlsx`, `Test cases-Magnus.xlsx`, `Defect Template.doc`) for the **JALA Student Skills Web Application (`Web App Requiremnt Doc.pdf` v1.0)** and **Magnus Document Management System (`FDD_DMS_2.1`)**.

## Project Structure

```text
manul-testing--jala/
├── README.md
├── .gitignore
├── docs/
│   └── jala_manual_testing_guide.html                           # Interactive HTML QA summary dashboard
├── templates/                                                   # Original JALA templates
│   ├── Test Scenarios-Magnus.xlsx
│   ├── Test cases-Magnus.xlsx
│   └── Defect Template.doc
├── 01-documentation-and-theory/
│   ├── 01_FDD_SRS_FRS_and_Artifacts.md                          # Items 1 & 2 (FDD/RD/SRS/FRS, Flowcharts, Wireframes)
│   └── 02_SDLC_STLC_Agile_Roles_TestingTypes.md                 # Items 17, 18, 19 & 21 (SDLC/STLC, Agile, Roles, Testing Types)
├── 02-test-scenarios-and-cases/
│   ├── Test_Scenarios_JALA_Student_Skills_and_Magnus.xlsx       # Items 3, 4 & 6 (25 Scenarios, Peer Review, Estimation)
│   └── Test_Cases_JALA_Student_Skills_and_Magnus.xlsx           # Items 5 & 7 (28 Test Cases w/ BVA/EP/DT/ST + Peer Review)
├── 03-defects-and-jira/
│   ├── 5_Defects_in_JALA_Defect_Template.docx                   # Item 8 (5 Defects in official Word format)
│   ├── 5_Defects_in_JALA_Defect_Template.md                     # Item 8 (Markdown version)
│   ├── JIRA_Import_5_Defects.csv                                # Item 9 (Ready-to-import JIRA CSV for MAG-101..105)
│   ├── JIRA_Defect_Logging_Guide.md                             # Item 9 (JIRA workflow & field mapping)
│   └── Defect_Log_and_Reports.xlsx                              # Items 8, 11 & 12 (Defect Log, Defect Status & Test Status)
├── 04-reports-and-matrices/
│   ├── Requirement_Traceability_Matrix.xlsx                     # Item 14 (100% RTM across 23 requirements)
│   ├── Daily_Weekly_Defect_Test_Status_Reports.md               # Items 10, 11, 12 & 13 (DSR Day 1-5, Defect/Test/Weekly Reports)
│   └── DSR_Email_Body.md                                        # Item 10 (Ready-to-send DSR email)
├── 05-plans-and-meetings/
│   ├── Test_Plan_and_Test_Strategy.md                           # Item 15 (Test Plan & Strategy)
│   └── Minutes_of_Meeting.md                                    # Item 16 (Kickoff, Peer Review & Defect Triage MoM)
├── 06-object-and-app-testing/
│   └── Object_and_System_Test_Cases.md                          # Item 20 (Pen, Water Bottle, Moon, Metro Card, Amazon Payment Gateway)
└── tests/
    ├── generate_excel_artifacts.py
    ├── generate_defect_docx.py
    └── verify_deliverables.py                                   # Automated verification of all artifacts & counts
```

## Key Results Summary (Student Creation & Core App)
- **25 Test Scenarios** authored, peer-reviewed, and estimated (**50.05 hrs**).
- **28 Test Cases** executed (`100%`): **23 Passed (82.1%)**, **5 Failed (17.9%)**.
- **Student Creation Tab**: Verified all 11 UI controls & end-to-end DB persistence (`TC_Create_10` Pass); caught 2 validation bugs (`DEF-002` numeric First Name, `DEF-003` >500-char Description SQL truncation).
- **5 Defects** drafted in JALA Defect Template + JIRA import CSV (`MAG-101`..`MAG-105`).
- **100% RTM Coverage** across all 23 requirements (`REQ-LOGIN-01`..`REQ-DELETE-02` & `FR_DMS`).

## Verification

```bash
python tests/verify_deliverables.py
```
