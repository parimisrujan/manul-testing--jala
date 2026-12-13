# Module 1 & 2: FDD, RD, FD, SRS, FRS & Key Requirements Artifacts

> Reference Documents Analyzed:
> - `Web App Requiremnt Doc.pdf` — *JALA Technologies Student Skills Project Functional Specifications (v1.0, Satish, 21st Apr 2021)*
> - `FDD_DMS_2 1_SIGNED OFF.doc` — *Functional Design Document: FDD_Document Management System (v2.1, Magnus Internal Audit, 30-Jul-2010 / Signed Off 6-Aug-2010)*

---

## 1. What are FDD, RD, FD, SRS, and FRS?

| Acronym | Full Form | Primary Purpose | Audience | Example from JALA Material |
| :--- | :--- | :--- | :--- | :--- |
| **RD / BRD** | Requirement Document / Business Requirement Document | Captures high-level **business needs**, goals, and scope from stakeholders (why the system is needed). | Clients, Product Managers, Business Analysts | *Business Requirements for Document Management System (v1.0.3)* referenced in `FDD_DMS_2.1` Sec 4.3 |
| **SRS** | Software Requirements Specification | Comprehensive technical & functional specification of **what** the software must do, including non-functional requirements (performance, security, constraints). | Architects, Developers, QA Engineers | IEEE-830 style spec defining functional + non-functional rules |
| **FRS** | Functional Requirement Specification | Details **specific system behaviors**, inputs, outputs, validations, and user interactions feature by feature. | Developers, Manual/Automation Testers | `Web App Requiremnt Doc.pdf` (Login, Home Grid, Student Creation, Edit, Delete) |
| **FDD** | Functional Design Document | Translates requirements into **detailed functional design**: use cases, screen wireframes/mockups, process flowcharts, icons, business rules, and role permissions. | Architects, UI/Devs, QA Engineers, Product Consultants | `FDD_DMS_2 1_SIGNED OFF.doc` (`FR_DMS_01` to `FR_DMS_13`, Figures 1–31) |
| **FD** | Functional Design (or Functional Document) | Short form often used interchangeably with FDD for module-level functional design specs. | Engineering & QA teams | Module-specific design docs |

---

## 2. Key Things in an FDD (Using `FDD_DMS_2.1` as Live Reference)

A production-grade Functional Design Document (`FDD_DMS_2 1_SIGNED OFF.doc`) contains:
1. **Title & Document Control**: Project name, Version (`2.1`), Date (`7/30/2010`), Author (`Tony`), Sign-off date (`6th August 2010`).
2. **Table of Contents, List of Figures, List of Tables**: Fast navigation across 70 pages, 31 figures, 7 tables.
3. **Version Control & Document Authorization**: Tracks Draft -> Peer Review (`John Wakeford`) -> Technical Review (`Avi Eyal`) -> Signed Off.
4. **Reviewers & Glossary of Terms**: e.g., `IA = Internal Audit`, reviewer emails (`JohnP@MAGNUS.com`, `AviS@MAGNUS.com`).
5. **Icons List (UI Legend)**: Exact active vs. greyed-out/disabled icon states (e.g., *Upload*, *Check In*, *Check Out*, *Lock*, *Unlock/Override*, *Signed Off*).
6. **Introduction**: Purpose, Management Summary, Inputs, **In-Scope** (upload, link, versioning, download) vs **Out-of-Scope** (creating/editing file contents inside IA), Assumptions.
7. **References & Contacts**: Linked specs (Permission Management FS v2.2.9, Adhoc Tasking FS v1.0) and stakeholder contacts.
8. **Process Flows (Flowcharts)**: End-to-end decision trees (Figures 1–3).
9. **Users & Roles**: Actor definitions (`Document User`).
10. **Functional Requirements — Use Cases (`FR_DMS_01` to `FR_DMS_13`)**: Each containing Summary, Actors, Preconditions, Triggers, Basic Flow, Alternate Flows, Postconditions, Business Rules, and GUI Screenshots.

---

## 3. Version History, Change Log, Wireframes, Flowcharts, Use Cases, and Prerequisites

### A. Version History & Change Log
- **Version History**: Tracks major (`1.0`, `2.0`) and minor (`1.1`, `2.1`) releases of a document or test artifact along with Date, Author, Status (`Draft`, `Reviewed`, `Signed Off`), and Approver.
  - *Example from `Web App Requiremnt Doc.pdf` (Sec 7)*: `04-21-2021 | v1.0 | Satish`.
  - *Example from `FDD_DMS_2.1` (Table 1)*: `v1.0 (25 May 2010)` -> `v1.8 (Bulk Upload added)` -> `v2.1 (Browse button replaced with icon, Signed Off 6 Aug 2010)`.
- **Change Log**: Granular summary of **what changed** between versions (e.g., in `Test cases-Magnus.xlsx`: `v1.0 Initial draft`, `v1.1 Updated as per review comments`, `v1.2 Updated as per review comments`).

### B. Wireframes & GUI Mockups
- Visual blueprints (low-fidelity sketches or annotated screenshots) showing layout, fields, buttons, menus, and error/confirmation dialogs before coding.
- *Example*: `FDD_DMS_2.1` Figures 4–31 show exact layouts for Upload Explorer, Check-In (`Minor`/`Major` radio buttons), Link-To Tree, and Delete Confirmation (`Yes`/`No`).

### C. Flowcharts (Process Flows)
- Step-by-step visual diagrams using standardized symbols (Start/Stop ovals, Process rectangles, Decision diamonds `YES/NO`).
- *Example*: Figures 1–3 in `FDD_DMS_2.1` trace decision branches for *Upload Document? -> Trigger Task? -> View Document Details? -> Download Document? -> Check Out? -> Link Doc to Entity Instances?*.

### D. Use Cases
- Structured behavioral specification detailing how an Actor achieves a goal:
  - **Use Case ID & Name**: e.g., `FR_DMS_02: Create New Document Containers`
  - **Actors**: Who interacts (`Document User`, `Admin`)
  - **Preconditions**: State required before starting (logged in, area/audit access, `Create` permission)
  - **Triggers**: User action starting the flow (clicking `Upload` icon)
  - **Basic Flow (Happy Path)** & **Alternate Flows**: Step-by-step system + user actions
  - **Postconditions**: Guaranteed state after completion
  - **Business Rules**: Constraints (e.g., warning if file > `20 MB`; status defaults to `Work Unplanned` if unlinked; `Signed Off` docs are locked unless `Unlock` permission is held).

### E. Prerequisites (Preconditions)
- Environmental, data, access, and state conditions that **must be satisfied before** executing a use case or test case.
- *Example (Student Edit/Delete)*: Admin must be logged in, and at least one Student record must already exist in the grid.
- *Example (`FR_DMS_03 Check In`)*: User has `Create`/`Update` permission, document is selected, and document is not checked out by another user.
