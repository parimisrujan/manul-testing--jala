# Module 15: Test Plan & Test Strategy

**Project**: JALA Technologies Student Skills Web Application & Magnus Document Management System  
**Version**: 1.0  
**Prepared By**: Parimi Srujan (QA Engineer)  
**Date**: 13 December 2026  

---

## PART A — TEST STRATEGY (High-Level Approach)

### 1. Testing Scope & Objectives
- Validate 100% of functional requirements in `Web App Requiremnt Doc.pdf` (v1.0) and `FDD_DMS_2 1_SIGNED OFF.doc` (v2.1).
- Ensure zero Severity-1 (Critical) open defects before production sign-off.
- Focus heavily on **Student Creation Tab** data integrity ("creation results"), **Home Grid Search/Pagination**, **Delete Confirmation**, and **DMS Check-In/Check-Out/Permissions**.

### 2. Testing Levels & Types
| Level / Type | Focus | Techniques |
| :--- | :--- | :--- |
| **Smoke Testing** | Login, Home Grid load, Student Creation Tab open, Create & Delete basic path | Positive happy paths |
| **Functional Testing** | All UI fields, validations, dropdowns, date pickers, file upload, DMS rules | EP, BVA, Decision Table, State Transition |
| **Integration Testing** | Login -> Home Grid -> Student Creation -> DB Persistence -> Edit -> Delete; DMS Entity Linking | End-to-end workflows |
| **System & Regression** | Cross-browser behavior (Chrome, Edge), pagination (`10/50/100`), error handling | Full suite + Bug fix regression |
| **UAT** | Business acceptance checks tagged `Is UAT TC = Yes` | Use Case testing |

### 3. Defect Management Strategy
- **Severity**: `S1 Critical` (crash/data loss/blocker), `S2 Major` (core feature broken, workaround exists), `S3 Moderate` (validation/UI flaw), `S4 Minor` (cosmetic).
- **Priority**: `P1 Urgent`, `P2 High`, `P3 Medium`, `P4 Low`.
- **Tooling**: JALA Defect Template (`.docx`), JIRA CSV (`MAG-101`..`MAG-105`), Excel Defect Log.

---

## PART B — TEST PLAN (Execution Blueprint)

### 1. In-Scope vs. Out-of-Scope
- **In-Scope**:
  - Student Skills App: Admin Login, Home Grid & Search, Student Creation Tab, Edit/Update Student, Pagination (10/50/100), Delete Student Confirmation.
  - Magnus DMS: `FR_DMS_01` to `FR_DMS_13` (Access, Upload >20MB warning, Check-In Minor/Major, Linking, Check-Out Lock/Override, Delete, Permissions).
- **Out-of-Scope**:
  - In-app document text editing (explicitly excluded in `FDD_DMS_2.1` Sec 4.5).
  - Non-admin student self-registration/login (excluded in `Web App Requiremnt Doc.pdf` Sec 2).

### 2. Entry & Exit Criteria
- **Entry Criteria**: Signed-off FRS/FDD, test environment accessible, build deployed, Smoke Test passed, Peer-reviewed Test Cases ready.
- **Exit Criteria**: 100% Test Cases executed, 100% Requirement Traceability Coverage, 0 Open S1/S2 defects, Test Summary Report & DSR/WSR approved.

### 3. Test Environment & Tools
- **OS**: Windows 11
- **Browsers**: Google Chrome 131, Microsoft Edge 131
- **Backend / DB**: JAVA / .NET / Python + SQL Server (per Spec Sec 1)
- **QA Tools**: MS Excel (Scenarios, Cases, RTM, Estimation), MS Word (Defect Template), JIRA (Bug Tracking), Git/GitHub (Artifact Versioning).

### 4. Schedule & Effort Estimation (5-Day Cycle)
| Day | Activity | Effort | Deliverable |
| :--- | :--- | :--- | :--- |
| **Day 1** | Requirement Analysis (FDD/FRS), Test Plan & Strategy | 8 hrs | Test Plan, Strategy, RTM skeleton |
| **Day 2** | Write 25 Test Scenarios + Estimation + Peer Review | 10 hrs | `Test_Scenarios...xlsx` (v1.1) |
| **Day 3** | Write 28 Test Cases (EP/BVA/DT/ST) + Peer Review | 12 hrs | `Test_Cases...xlsx` (v1.1) |
| **Day 4** | Execute Test Cases, Draft 5 Defects, Log in JIRA | 12 hrs | `5_Defects...docx`, `JIRA_Import...csv`, DSR |
| **Day 5** | Retest, RTM Completion, Object TCs, Status Reports, Sign-off | 8.05 hrs | RTM, TSR, WSR, DSR, MoM |
| **Total** | **5-Day Manual Testing Cycle** | **50.05 hrs** | Complete QA Package |

### 5. Risks & Mitigations
| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| Ambiguity in Student Name/Mobile validation rules | Medium | Confirmed rules via BA Peer Review & documented BVA assumptions |
| Large file (>20 MB) upload timeout in DMS | Medium | Explicitly tested `19.5 MB` vs `21.0 MB` boundary per `FR_DMS_02` |
| Unhandled DB truncation on 500-char Description | High | Logged as `DEF-003` (`S1/P1`) to enforce UI + API length checks |
