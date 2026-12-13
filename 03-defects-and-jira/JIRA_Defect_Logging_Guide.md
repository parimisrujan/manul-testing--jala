# Module 9: Logging 5 Defects in Bug Tracking Tool — JIRA

This guide documents how the 5 drafted defects (`DEF-001` to `DEF-005` / JIRA keys `MAG-101` to `MAG-105`) are logged and tracked in **JIRA** (and includes a ready-to-import `JIRA_Import_5_Defects.csv`).

---

## 1. JIRA Defect Workflow (Lifecycle)

```text
New / Open  -->  In Progress  -->  Fixed / Ready for QA  -->  Re-testing  -->  Closed
                      |                                              |
                      +--> Deferred / Rejected / Duplicate           +--> Reopened (if Re-test fails)
```

---

## 2. Standard JIRA Fields Filled for Each Defect

| JIRA Field | Value / Standard Used |
| :--- | :--- |
| **Project** | JALA Student Skills / Magnus (`MAG`) |
| **Issue Type** | `Bug` |
| **Summary** | Concise `<Symptom> + <Location>` title |
| **Priority** | `Highest (P1)`, `High (P2)`, `Medium (P3)` |
| **Severity (Custom Field)** | `S1 (Critical)`, `S2 (Major)`, `S3 (Moderate)` |
| **Component/s** | `Home Page / Student Search`, `Student Creation Tab`, `Home Page / Pagination`, `Delete Student Record` |
| **Affects Version** | `1.0.0` |
| **Environment** | `Chrome 131 / Windows 11`, `Edge 131 / Windows 11` |
| **Description** | Preconditions + Steps to Reproduce + Expected Result + Actual Result + Linked Test Case ID |
| **Attachment** | Screenshot / Screen recording + `5_Defects_in_JALA_Defect_Template.docx` |

---

## 3. Summary of 5 Defects Logged in JIRA

| JIRA Key | Defect ID | Module | Severity | Priority | Test Case ID | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MAG-101** | DEF-001 | Home Page / Search | S2 (Major) | P2 (High) | `TC_Home_03` | Open |
| **MAG-102** | DEF-002 | Student Creation Tab | S3 (Moderate) | P2 (High) | `TC_Create_04` | Open |
| **MAG-103** | DEF-003 | Student Creation Tab | S1 (Critical) | P1 (Urgent) | `TC_Create_09` | Open |
| **MAG-104** | DEF-004 | Home Page / Pagination | S3 (Moderate) | P3 (Medium) | `TC_Edit_03` | Open |
| **MAG-105** | DEF-005 | Delete Student Record | S3 (Moderate) | P2 (High) | `TC_Delete_01` | Open |

> **Tip for Live JIRA Import**: In JIRA Cloud/Server, go to **Issues -> Import Issues from CSV** and upload `03-defects-and-jira/JIRA_Import_5_Defects.csv` to bulk-create all 5 defects in one click.
