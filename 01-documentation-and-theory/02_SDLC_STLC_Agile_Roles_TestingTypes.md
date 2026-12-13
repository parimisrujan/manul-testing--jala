# Module 17, 18, 19 & 21: SDLC, STLC, Agile/Scrum, Team Roles & Types of Testing

---

## 1. SDLC vs. STLC (Item 17)

### Software Development Life Cycle (SDLC)
1. **Requirement Gathering & Analysis**: Collect business needs -> Produce BRD/SRS/FRS.
2. **System Design (HLD / LLD)**: Architecture, database schema, FDD & wireframes.
3. **Implementation / Coding**: Developers write source code (e.g., Java, .NET, Python, SQL Server).
4. **Testing**: QA validates code against requirements (Unit, Integration, System, UAT).
5. **Deployment**: Release to Staging / Production environments.
6. **Maintenance**: Bug fixes, patches, enhancements.

### Software Testing Life Cycle (STLC)
| Phase | Key Activities | Entry Criteria | Deliverables (Exit Criteria) |
| :--- | :--- | :--- | :--- |
| **1. Requirement Analysis** | Study FRS/FDD, identify testable requirements, clarify gaps | SRS/FRS/FDD available | RTM (initial), Clarification log |
| **2. Test Planning** | Define scope, approach, tools, schedule, effort estimation | Requirement analysis done | Test Plan, Test Strategy, Estimation Sheet |
| **3. Test Case Development** | Write Test Scenarios, Test Cases, Test Data; Peer Review | Approved Test Plan | Reviewed Test Scenarios, Test Cases, Test Data |
| **4. Test Environment Setup** | Configure browser/OS/DB/URL, test accounts, smoke check | Build & env specs ready | Environment readiness checklist, Smoke test pass |
| **5. Test Execution** | Execute TCs, log Pass/Fail, raise defects, re-test & regress | Build deployed & Smoke passed | Test Execution Report, Defect Reports (JIRA) |
| **6. Test Cycle Closure** | Analyze metrics, Test Summary Report, Lessons Learned | Exit criteria met (0 Sev-1/2 open) | Test Closure / Summary Report, DSR/WSR |

---

## 2. Agile, Sprint & Scrum Meetings (Item 18)

- **Agile**: Iterative, incremental software delivery methodology emphasizing working software, customer collaboration, and rapid response to change (2–4 week iterations).
- **Scrum**: Popular Agile framework using fixed-length iterations called **Sprints** (typically 2 weeks).
- **Scrum Artifacts**: Product Backlog, Sprint Backlog, Product Increment.
- **Scrum Ceremonies (Meetings)**:
  1. **Sprint Planning**: Team selects stories from Product Backlog into Sprint Backlog and estimates effort (Story Points).
  2. **Daily Stand-up (Daily Scrum)**: 15-minute time-boxed sync — *What did I do yesterday? What will I do today? Any blockers?*
  3. **Sprint Review (Demo)**: Team demonstrates completed potentially shippable increment to Product Owner & stakeholders.
  4. **Sprint Retrospective**: Team reflects on *What went well, What didn't, Action items for next Sprint*.
  5. **Backlog Refinement (Grooming)**: Clarifying upcoming stories and acceptance criteria.

---

## 3. Roles & Responsibilities of Each Team Member (Item 19)

| Role | Core Responsibilities |
| :--- | :--- |
| **Product Manager / Product Owner** | Defines product vision, prioritizes backlog, approves FDD/FRS (e.g., *Satish* / *John Wakeford*). |
| **Business Analyst (BA)** | Gathers requirements, writes BRD/FDD/Use Cases, clarifies functional queries, reviews Test Scenarios & Test Cases. |
| **Project Manager / Scrum Master** | Facilitates Scrum ceremonies, removes blockers, tracks schedule, risks, and sprint velocity. |
| **Software Architect / Tech Lead** | Designs system architecture, tech stack, integrations, code standards. |
| **Developer (Frontend / Backend / DB)** | Implements features, writes unit tests, fixes defects logged by QA. |
| **QA Lead / Test Manager** | Creates Test Plan & Test Strategy, estimates testing effort, assigns tasks, reviews DSR/WSR, signs off releases. |
| **Manual Test Engineer (QA)** | Analyzes FRS/FDD, writes Scenarios & Test Cases, executes tests, logs & retests defects, maintains RTM & DSR. |
| **Automation Test Engineer** | Automates regression suites (Selenium/Playwright/API) for repeatable builds. |
| **DevOps / Release Engineer** | Manages CI/CD pipelines, test/staging/prod deployments, environment health. |

---

## 4. Types of Testing (Item 21)

### a. Re-testing vs. Regression Testing
- **Re-testing**: Verifying a **specific failed test case** after a developer fixes the defect to confirm the bug is resolved (e.g., retesting `Mag-21` Employee Search server error).
- **Regression Testing**: Testing **unchanged modules** after a bug fix or new feature to ensure nothing else broke (e.g., verifying Login and Student Creation still work after fixing Delete confirmation).

### b. Performance Testing
- Evaluates speed, responsiveness, stability, and scalability under load (Load, Stress, Endurance, Spike testing).
- *Example in `FDD_DMS_2.1`*: Verifying warning triggers when upload > `20 MB` and checking grid load time with `100` records per page in Student Skills App.

### c. Smoke Testing vs. Sanity Testing
- **Smoke Testing ("Build Verification")**: Shallow, wide check of critical end-to-end paths on a **new build** to decide if it's stable enough for detailed QA (e.g., App launches, Admin logs in, Student Creation tab opens, Student created).
- **Sanity Testing**: Narrow, deep check of a **specific changed/fixed feature** on a relatively stable build before full regression.

### d. Ad-hoc vs. Exploratory Testing
- **Ad-hoc Testing**: Informal testing without documentation or test cases, relying on tester intuition to break the app.
- **Exploratory Testing**: Simultaneous **learning, test design, and test execution** (time-boxed charters, e.g., testing special characters/emojis in Student Description 500-char box).

### e. Functional, Integration, System, and UAT Testing
- **Functional Testing**: Validates every feature against FRS/FDD specifications (inputs, business rules, outputs).
- **Integration Testing**: Tests interfaces & data flow between modules (e.g., Student Creation form -> Database -> Home Page Grid -> DMS Document Linking to Risk/Control entities).
- **System Testing**: End-to-end testing of the **complete integrated system** in a production-like environment (functional + non-functional).
- **UAT (User Acceptance Testing)**: Final validation by business users/clients (`Alpha`/`Beta`) confirming real-world readiness before Go-Live.

### f. White Box Testing vs. Black Box Testing
- **White Box Testing**: Tests internal code structure, branches, loops, SQL queries, and paths (done mainly by developers via Unit Testing, Code Coverage).
- **Black Box Testing**: Tests external functionality **without seeing source code**, using techniques like **Equivalence Partitioning**, **Boundary Value Analysis**, **Decision Tables**, **State Transition**, and **Error Guessing** (primary focus of Manual QA).
