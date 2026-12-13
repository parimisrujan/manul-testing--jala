# Modules 10, 11, 12 & 13: Daily Status Report (DSR), Defect Status Report, Test Status Report & Weekly Status Report

---

## 1. Daily Status Reports (DSR) — Days 1 to 5 (Item 10)

### DSR — Day 1 (09 Dec 2026)
- **Task Completed**: Studied `Web App Requiremnt Doc.pdf`, `FDD_DMS_2.1`, and `Manual Testing.pdf`; attended QA Kickoff; drafted Test Plan & Test Strategy.
- **Blockers**: None.
- **Plan for Tomorrow**: Write 25 Test Scenarios and Effort Estimation Sheet.

### DSR — Day 2 (10 Dec 2026)
- **Task Completed**: Authored 25 Test Scenarios (`TS_Login_01`–`TS_DMS_06`) in JALA Excel template; completed 50.05-hr Test Case Estimation; addressed initial peer review comments.
- **Blockers**: None.
- **Plan for Tomorrow**: Design 28 Test Cases using EP, BVA, Decision Table, State Transition & Error Guessing.

### DSR — Day 3 (11 Dec 2026)
- **Task Completed**: Completed 28 Test Cases (`TC_Login_01`–`TC_DMS_04`), Peer Review (`PR-TC-01`–`05`), and BA Sign-Off.
- **Blockers**: None.
- **Plan for Tomorrow**: Execute Smoke, Functional & Creation tests; draft and log defects.

### DSR — Day 4 (12 Dec 2026)
- **Task Completed**: Executed 28/28 Test Cases (23 Passed, 5 Failed); drafted 5 defects (`DEF-001`–`DEF-005`) in Defect Template and prepared JIRA CSV (`MAG-101`–`MAG-105`).
- **Blockers**: `DEF-003` (S1 Critical) Description >500 chars causes SQL truncation error.
- **Plan for Tomorrow**: Finalize RTM, Object Test Cases, Defect/Test/Weekly Status Reports, and send final DSR.

### DSR — Day 5 (13 Dec 2026 — Final)
- **Task Completed**: Finalized Requirement Traceability Matrix (100% coverage across 23 requirements), Object/App Test Cases (Pen, Water Bottle, Moon, Metro Card, Amazon Payment Gateway), Defect Triage MoM, and Weekly/Test/Defect Status Reports.
- **Execution Summary**: `28 Planned | 28 Executed | 23 Passed (82.1%) | 5 Failed (17.9%) | 0 Blocked`.
- **Open Defects**: 5 (`1 S1-Critical`, `1 S2-Major`, `3 S3-Moderate`).

---

## 2. Defect Status Report (Item 11)

| Defect ID | JIRA Key | Module | Summary | Severity | Priority | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DEF-001` | `MAG-101` | Home Page / Search | Partial Mobile search returns 0 records | S2 (Major) | P2 (High) | Open |
| `DEF-002` | `MAG-102` | Student Creation | First Name accepts numeric-only input (`12345`) | S3 (Moderate) | P2 (High) | Open |
| `DEF-003` | `MAG-103` | Student Creation | Description >500 chars causes SQL truncation error | S1 (Critical) | P1 (Urgent) | Open |
| `DEF-004` | `MAG-104` | Home / Pagination | Selecting 100 records/page resets back to 10 | S3 (Moderate) | P3 (Medium) | Open |
| `DEF-005` | `MAG-105` | Delete Student | Popup shows literal `<<Student Name>>` | S3 (Moderate) | P2 (High) | Open |

- **Severity Breakdown**: S1 Critical = `1 (20%)`, S2 Major = `1 (20%)`, S3 Moderate = `3 (60%)`, S4 Minor = `0 (0%)`.
- **Status Breakdown**: Open = `5 (100%)`, Fixed/Closed = `0 (0%)`.

---

## 3. Test Status Report (Item 12)

| Module | Total TCs | Executed | Passed | Failed | Blocked | Pass Rate |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Login Page | 4 | 4 | 4 | 0 | 0 | **100.0%** |
| Home Page & Search | 4 | 4 | 3 | 1 | 0 | **75.0%** |
| Student Creation Tab | 11 | 11 | 9 | 2 | 0 | **81.8%** |
| Edit / Update & Pagination | 3 | 3 | 2 | 1 | 0 | **66.7%** |
| Delete Student Record | 2 | 2 | 1 | 1 | 0 | **50.0%** |
| Magnus DMS (`FR_DMS`) | 4 | 4 | 4 | 0 | 0 | **100.0%** |
| **OVERALL TOTAL** | **28** | **28** | **23** | **5** | **0** | **82.1%** |

- **Smoke Test Status**: 7/7 Smoke TCs Passed (`100%`).
- **UAT Readiness**: **Hold** pending fix & re-test of `DEF-003` (S1) and `DEF-001` (S2).

---

## 4. Weekly Status Report (WSR) — Week of 09–13 Dec 2026 (Item 13)

- **Overall Health**: **AMBER** (100% test execution & RTM coverage achieved; 1 Critical S1 defect open).
- **Accomplishments This Week**:
  - Completed Requirement Analysis for Student Skills Spec v1.0 & Magnus DMS FDD v2.1.
  - Authored & peer-reviewed 25 Test Scenarios and 28 Test Cases (100% RTM coverage).
  - Executed all 28 tests, drafted 5 defects in official template, and generated JIRA CSV import.
  - Completed Test Plan, Test Strategy, Estimation (`50.05 hrs`), MoM, and 5 Object Test Case suites.
- **Key Risks & Action Items**:
  - *Action*: Dev team to fix `MAG-103` (`DEF-003`) & `MAG-101` (`DEF-001`) by next build for QA re-testing and regression.
