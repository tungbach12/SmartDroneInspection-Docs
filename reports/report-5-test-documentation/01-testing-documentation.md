---
title: "Report 5 - Software Test Documentation"
document_type: report5-doc-section
weight: 15
source: "Report5_Test Documentation.docx"
---

# II. Testing Documentation

## 1. Scope of Testing

### 1.1 In-Scope

Testing covers the 24 features in Report 3 and the eight quality requirements from NFR-01 to NFR-08. The team checks the four roles across the inspection lifecycle. Customers register buildings and request inspections. Managers review requests, prepare contracts and assign work. Inspectors record field evidence and submit reports. Independent reviewers publish reports for Customer acceptance. The financial checks cover deposits, balances, payouts and refunds.

### 1.2 Out-of-Scope

Aircraft control, legal clearance decisions and physical repairs fall outside the product scope. Payment checks cover the platform's response to provider confirmations. Bank processing times and the internal operation of external services fall outside the test environment.

## 2. Test Strategy

Testers group equivalent inputs and choose values at, below and above each limit. State transition tests check which actions become available after acceptance, expiry or cancellation. Scope isolation tests repeat a sensitive action under another account. AI tests compare the primary detection route with the fallback route and check that the Inspector can verify each finding.

### 2.1 Testing Types

Functional tests verify workflow rules, permitted state transitions, duplicate guards, and input limits such as attachment sizes and configurable scheduling lead times. Security tests verify authentication protection, session validity, and data isolation by role, ownership, and assignment.

Integration and system tests verify evidence pipelines, AI fallback behavior, payment webhook signature checks, response times, and published-report integrity. Interface and regression tests verify English and Vietnamese localization, dark-mode theme behavior, and cross-release stability.

### 2.2 Test Levels

| Type of Tests | Unit | Integration | System | Acceptance |
| --- | :---: | :---: | :---: | :---: |
| Functional and Business Rule Testing | X | X | X | X |
| Domain State Machine Transition Testing | X | X | X | X |
| API and Database Persistence Testing | | X | X | |
| Security and Scope Isolation Testing | X | X | X | X |
| AI Vision, Narrative Drafting and Fallback Testing | X | X | X | X |
| Performance, Payment Webhook and Report Integrity Testing | | X | X | X |
| User Interface, Localization and Regression Testing | X | X | X | X |

### 2.3 Supporting Tools

| Purpose | Tool | Vendor or in-house | Version |
| --- | --- | --- | --- |
| Backend unit and integration testing | JUnit Jupiter, Spring Boot Test, MockMvc | Open Source and Broadcom | `JUnit 6.0.3` and `4.1.0` |
| Containerized database and storage harness | Testcontainers (PostgreSQL 17 and S3Mock) | AtomicJar and Docker | `2.0.5` (`PostgreSQL 17`) |
| Architectural boundary verification | Spring Modulith Test | Broadcom | `2.1.1` |
| Backend coverage measurement | JaCoCo Maven Plugin | EclEmma | `0.8.13` |
| Frontend component and unit testing | Vitest, React Testing Library, JSDOM | Open Source | `5.0.1` and `16.3.3` |
| Mobile widget and repository testing | Flutter Test, Dart Analyzer | Google | `Flutter 3.47.2` |
| Report workbook generation and verification | Custom Python Office Open XML (OOXML) exporter and unittest suite | In-house | `Python 3.12+` |

## 3. Test Plan

The test plan assigns feature ownership across all four team members, specifies the execution environment, and tracks five verification milestones.

### 3.1 Human Resources

| Team member | Role | Responsibilities and comments |
| --- | --- | --- |
| Trần Hoàng Trung Hiếu (`SE184212`) | Project Leader and Tester (`FE-01` to `FE-07`) | Owns test cases and regression runs for authentication, OTP, and 4-role RBAC (`FE-01`), partner admission (`FE-02`), drone fleet (`FE-03`), airspace map (`FE-04`), financial ledger (`FE-05`), building asset registry and reference documents (`FE-06`), and restricted-airspace advisories (`FE-07`), plus Customer Mobile co-testing. |
| Phùng Trung Quốc (`SE170027`) | Backend and Mobile Engineer and Tester (`FE-08` to `FE-12`) | Owns test cases and regression runs for service requests, inspection checkpoints, and VND quotes (`FE-08`), signed contracts and dispatch (`FE-09`), Order, Partner, and Inspection Chat (`FE-10`), assignment timeout (`FE-11`), and notifications (`FE-12`). |
| Trần Tùng Bách (`SE180220`) | Full-Stack and AI Engineer and Tester (`FE-13` to `FE-18`) | Owns test cases and regression runs for flight permits (`FE-13`), field telemetry (`FE-14`), evidence and chunked video pipeline (`FE-15`), YOLO11 and fallback confirmation (`FE-16`), `DroneKnowledgeAI` RAG and drafting (`FE-17`), and report publication (`FE-18`), plus backend architecture and Mobile co-testing. |
| Trương Thái Như (`SE180082`) | Full-Stack Engineer and Tester (`FE-19` to `FE-24`) | Owns test cases and regression runs for Customer acceptance (`FE-19`), Sepay VietQR and VNPay settlement (`FE-20`), payment deadlines and documents (`FE-21`), Inspector payouts (`FE-22`), refunds and receivables (`FE-23`), and re-inspection (`FE-24`), plus automated test reconciliation and Report 5 workbook maintenance. |
| Supervisors | Reviewers | Review test strategy, audit traceability across Reports 3 to 5, and evaluate defence readiness. |

### 3.2 Test Environment

| Purpose | Tool | Vendor or in-house | Version |
| --- | --- | --- | --- |
| Application runtime | Java 21 with Spring Boot Modulith | Eclipse Temurin and Broadcom | `Java 21` (`4.1.0`) |
| Relational database | PostgreSQL with 59 application tables and two infrastructure tables, 61 in total | PostgreSQL Global Development Group | `17` |
| Object storage | MinIO | MinIO Inc. | `RELEASE.2025` |
| Test containers | Testcontainers with PostgreSQL 17 and S3Mock | AtomicJar and Docker | `PostgreSQL 17` |
| Computer vision service | FastAPI with Ultralytics YOLO11s | Python and Ultralytics | `YOLO11s` |
| Web client under test | Chrome and Edge (desktop) | Google and Microsoft | Evergreen |
| Mobile client under test | Flutter test runner and Android client | Google | `Flutter 3.47.2` |
| Local execution platform | Windows 11 with PowerShell and Git Bash | Microsoft | `10.0.26200` |

### 3.3 Test Milestones

| Milestone Task | Start Date | End Date |
| --- | --- | --- |
| Milestone 1: Unit and migration foundation gate | `2026-09-15` | `2026-10-08` |
| Milestone 2: Core inspection, storage, detection, and report integration testing | `2026-10-09` | `2026-10-22` |
| Milestone 3: Review baseline and core building-inspection scope alignment | `2026-10-23` | `2026-10-27` |
| Milestone 4: Four-role, multi-flow consolidation across `MF1` to `MF4` with contracts and payment | `2026-10-28` | `2026-11-04` |
| Milestone 5: Final regression, 24-feature decomposition (`FE-01` to `FE-24`), staging walkthrough, and defence rehearsal | `2026-11-05` | `2026-12-15` |

## 4. Test Cases

The Test Report workbook lists 154 acceptance cases. Each feature sheet specifies the starting conditions, numbered actions, expected outcome and three rounds of results. For example, TC-20-03 checks that a Customer with an accepted 11,000,000 VND order and a confirmed 3,300,000 VND deposit sees 7,700,000 VND due.

The Unit Test workbook maps 228 selected checks to 14 groups. The matrix distinguishes normal inputs, invalid inputs and boundary values.

| No. | Workbook | Test cases | Coverage |
| --- | --- | --- | --- |
| 1 | Report5TestReport.xlsx | 154 | Feature 1 to Feature 24, three rounds (154 Passed, 0 Pending) |
| 2 | Report5UnitTest.xlsx | 228 | Function 1 to Function 14, normal, invalid and boundary inputs |

## 5. Test Reports

### 5.1 System Testing

The team recorded the following results in Test Report v3.43. Each round tracks 154 cases across all 24 features (154 executed, 0 Pending). The final column shows the proportion of executed cases that passed.

| Round | Cases | Passed | Failed | Pending | N/A | Pass rate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 154 | 154 | 0 | 0 | 0 | 100% |
| 2 | 154 | 154 | 0 | 0 | 0 | 100% |
| 3 | 154 | 154 | 0 | 0 | 0 | 100% |

![System test results for all 24 features](assets/system-testing.png)

*Figure 5.1 — System Testing*

### 5.2 Unit Testing

The unit test workbook records 228 passes across 14 groups with zero lack of test cases. The cases cover 95 normal inputs, 77 invalid inputs and 56 boundary values. The Statistics sheet reports the outcome and input mix for each group.

![Unit test outcomes and input categories](assets/unit-testing.png)

*Figure 5.2 — Unit Testing*

The recorded results apply to the tested scenarios and environments. The workbook identifies the tester and date for each execution. The automated test inventory measures the breadth of checks available to the team. It does not establish a pass rate for a new build.
