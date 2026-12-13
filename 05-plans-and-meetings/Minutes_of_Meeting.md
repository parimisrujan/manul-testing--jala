# Module 16: Minutes of Meeting (MoM)

---

## Meeting 1 — QA Kickoff & Requirement Walkthrough
- **Date / Time**: 09 Dec 2026 | 10:00 AM – 10:45 AM IST
- **Attendees**: Satish (Product Manager), John (BA), Bharath (QA Lead), Parimi Srujan (QA Engineer), Neeraja (Peer QA)
- **Agenda**: Walkthrough of `Web App Requiremnt Doc.pdf` (v1.0) & `FDD_DMS_2.1`.
- **Key Discussions & Decisions**:
  1. Confirmed **Only Admin Login** is permitted for the Student Skills application.
  2. Confirmed Student Creation Tab must validate **500 characters max** on Description and provide exact 6 Qualification options (`B. Tech`, `MCA`, `Graduation`, `Post-Graduation`, `MBA`, `Others`).
  3. Confirmed Magnus DMS (`FR_DMS_01`–`FR_DMS_13`) requires testing `>20 MB` upload warning and Minor/Major auto-versioning.
- **Action Items**:
  - *Parimi Srujan*: Draft 25 Test Scenarios & Effort Estimation by Day 2 EOD.
  - *Neeraja*: Conduct Peer Review on Test Scenarios & Test Cases.

---

## Meeting 2 — Test Artifact Peer Review & Sign-Off
- **Date / Time**: 11 Dec 2026 | 03:00 PM – 03:40 PM IST
- **Attendees**: John (BA), Neeraja (Peer QA), Parimi Srujan (QA Engineer)
- **Agenda**: Review `Test_Scenarios...xlsx` and `Test_Cases...xlsx`.
- **Key Discussions & Decisions**:
  1. Added explicit Boundary Value Analysis (`9/10/11` mobile digits; `499/500/501` description chars; `10/50/100` pagination).
  2. Added negative file upload scenario (`.exe`/`.txt` rejection for Profile Image).
  3. Both Peer QA and BA signed off on all 25 Scenarios and 28 Test Cases.
- **Action Items**:
  - *Parimi Srujan*: Begin execution & log defects in Defect Template + JIRA CSV.

---

## Meeting 3 — Defect Triage & Weekly Status Review
- **Date / Time**: 13 Dec 2026 | 05:00 PM – 05:30 PM IST
- **Attendees**: John (BA), Backend Dev, Frontend Dev, QA Lead, Parimi Srujan (QA Engineer)
- **Agenda**: Triage 5 open defects (`MAG-101` to `MAG-105`) and review Test Status Report.
- **Key Discussions & Decisions**:
  1. **MAG-103 (`DEF-003`)** — Description >500 chars SQL truncation — accepted as **S1 Critical / P1 Urgent**; Frontend `maxlength=500` + Backend validation assigned for immediate hotfix.
  2. **MAG-101 (`DEF-001`)** — Partial mobile search — assigned to Backend Dev (`LIKE '%query%'`).
  3. **MAG-102 (`DEF-002`)** & **MAG-105 (`DEF-005`)** — Alphabetic validation & Delete dialog `<<Student Name>>` interpolation — assigned to Frontend Dev (`P2 High`).
  4. **MAG-104 (`DEF-004`)** — Pagination 100 reset — targeted for next sprint patch (`P3 Medium`).
- **Action Items**:
  - *Dev Team*: Deliver fix build for `MAG-101..105`.
  - *Parimi Srujan*: Send Final DSR, WSR, TSR, and Defect Status Report to QA Lead/Manager.
