---
title: "Report 6 - Release Package and User Guides"
document_type: report6-section
weight: 15
source: "Report6_Software User Guides.docx"
---

# II. Release Package & User Guides

## 1. Deliverable Package

This release package contains all engineering, database, testing, and documentation deliverables produced for SmartDroneInspection (`GFA26SE139`, Team `FA26SE112`).

| No. | Deliverable Item | Description |
| --- | --- | --- |
| 1 | Project Schedule and Tracking | Task schedule, milestone dates, and effort tracking against the weighted plan in Report 2 (`208` man-days). |
| 2 | Project Backlog | Twenty-four atomic features (`FE-01` to `FE-24`) organized across four connected main flows (`MF1` to `MF4`). |
| 3 | Source Codes | Four repositories: Spring Boot backend (`SmartDroneInspection-Backend`), React web portal (`SmartDroneInspection-Frontend`), Flutter Customer mobile app (`SmartDroneInspection-Mobile`), and documentation set (`SmartDroneInspection-Docs`). |
| 4 | Database Script(s) | Forward-only Flyway migration scripts building the PostgreSQL 17 release schema. See Report 4, Section 2 for the database architecture and physical schema. |
| 5 | Final Report Document | Capstone Reports 1 to 7 exported against the official university templates. |
| 6 | Test Cases Document | `Report5_Test Report.xlsx` (version 3.30, 24 feature sheets, 80 active verified cases, 0 N/A) and `Report5_Unit Test.xlsx` (version 1.0, 14 functional unit-test sheets and 202 traced JUnit 5 cases), backed by Report 5, Section 5. |
| 7 | Defects List | Defect log tracking resolved defect `DEF-01` (mobile role enum cleanup) and open tooling defect `DEF-02` (older E2E runner path). |
| 8 | Issues List | Known operational boundaries and out-of-scope items documented in Report 3, Section 3.26. |
| 9 | Slide | Final defence presentation deck covering architecture, live demonstration flows, and verification metrics. |

## 2. Installation Guides

Follow the hardware, software, and component setup instructions below to run the complete SmartDroneInspection stack locally.

### 2.1 System Requirements

#### 2.1.1 Hardware Requirements

| Resource | Minimum | Recommended |
| --- | --- | --- |
| Processor (CPU) | 64-bit x86 processor, 4 logical cores | 64-bit x86 or Apple Silicon processor, 8+ logical cores |
| Memory (RAM) | 8 GB RAM | 16 GB RAM (for concurrent Docker, YOLO11 inference, and Android emulator) |
| Disk Space | 40 GB free SSD storage | 60 GB+ free SSD storage |
| Network | Local loopback plus outbound HTTPS for npm, Maven, and payment sandboxes | Broadband connection; UDP port `14551` and TCP port `5762` open locally if testing MAVLink telemetry |

#### 2.1.2 Software Requirements

| Software | Name / Version | Description |
| --- | --- | --- |
| Operating System | Windows 11, macOS 14+, or Ubuntu 22.04+ | Host platform supporting Docker Engine and local client toolchains. |
| Container Runtime | Docker Engine 27+ with Docker Compose v2 | Runs PostgreSQL 17, MinIO, FastAPI YOLO11s, SmartDroneHub, and the backend API service. |
| Java Development Kit | Eclipse Temurin Java 21 (LTS) | Required to build and run the backend service and verification suite. |
| Relational Database | PostgreSQL 17 with vector search support | Stores platform operational data and knowledge-retrieval embeddings. |
| Object Storage | MinIO (Docker Compose image) | S3-compatible storage hosting inspection photos, chunked video, permits, and signed contracts in `inspection-evidence`. |
| Node.js Runtime | Node.js 22+ and npm 10+ | Runs the React 19 + TypeScript + Vite web portal development server and Vitest suite. |
| Mobile SDK | Flutter 3.x and Android SDK (API 34+) | Builds and runs the Customer-only Android mobile application. |
| AI Vision Service | Python 3.11 with FastAPI and Ultralytics YOLO11s | Runs automated building-defect detection (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`). |
| Web Browser | Google Chrome or Microsoft Edge (Evergreen) | Desktop browser for the four role-scoped web portals. |

### 2.2 Installation Instruction

Clone the four sibling repositories (`SmartDroneInspection-Backend`, `SmartDroneInspection-Frontend`, `SmartDroneInspection-Mobile`, and `SmartDroneInspection-Docs`) into the same workspace folder before running the component steps below.

#### 2.2.1 Backend and Infrastructure (Docker Compose & Spring Boot)

1. Open a terminal in `SmartDroneInspection-Backend`.
2. Copy `.env.example` to `.env` and set PostgreSQL credentials, MinIO keys, JWT signing secrets, web origin (`http://localhost:3000`), and the bootstrap Administrator email and password. Configure SMTP variables if you want live registration emails.
3. Start the full backend stack:

```bash
docker compose up -d --build
```

4. Check container status with `docker compose ps` and open `http://localhost:8080/actuator/health`. Wait until the endpoint returns `{"status":"UP"}` before connecting the web or mobile clients.

#### 2.2.2 Database Setup & Verification

PostgreSQL 17 with vector search starts automatically inside Docker Compose. During backend startup, the platform applies release database setup and seeds baseline reference data automatically. To verify database setup locally, start Docker Engine and run the backend verification suite from the backend directory:

```bash
.\mvnw.cmd test
```

#### 2.2.3 Web Portal (React & Vite)

1. Open a terminal in `SmartDroneInspection-Frontend`.
2. Install packages and launch the development server:

```bash
npm install
npm run dev
```

3. Open `http://localhost:3000` in Chrome or Edge and confirm that the public landing and sign-in pages load. Vite proxies `/api` requests to `http://localhost:8080` by default.

#### 2.2.4 Customer Mobile App (Flutter)

1. Open a terminal in `SmartDroneInspection-Mobile`.
2. Verify your Flutter environment and install dependencies:

```bash
flutter doctor
flutter pub get
```

3. Start an Android emulator and launch the application pointing to the local backend:

```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8080/api/v1
```

On a physical Android device, replace `10.0.2.2` with your host machine's local IP address on the same network.

#### 2.2.5 First Sign-In Verification and Troubleshooting

Sign in to `http://localhost:3000` using the bootstrap Administrator credentials configured in `.env`. Change the initial password immediately and confirm that **Platform accounts** opens.

| Symptom | Likely Cause | Recommended Resolution |
| --- | --- | --- |
| Backend fails to start | Failing dependency health check or missing environment variable | Run `docker compose logs backend` to verify database connectivity, mail configuration, and required secrets. |
| JWT signing error on sign-in | Secret length in `.env` is shorter than the required key bit length | Regenerate the signing key in `.env` to match `.env.example` and restart the backend service. |
| File upload or preview fails | Object storage container is unhealthy or bucket has not been initialized | Confirm that the MinIO service is healthy and the inspection evidence bucket is present. |
| Mobile app cannot connect | Emulator or phone points at `localhost` instead of the host machine | Set `API_BASE_URL` to `http://10.0.2.2:8080/api/v1` on Android emulators or your host LAN IP on physical phones. |
| AI Vision returns no detections | Vision service or external fallback key is unreachable | Confirm that the AI Vision container is running cleanly before triggering batch detection again. |

## 3. User Manual

The screenshots in this manual use sample accounts and building records across live web and mobile workflows.

### 3.1 Overview

SmartDroneInspection separates operational duties across four canonical roles. Each role signs in to its own dedicated web portal, while the mobile application serves Customers exclusively.

| Actor | Platform | Primary Responsibilities |
| --- | --- | --- |
| **Administrator (`ADMIN`)** | Web Portal (Administrator) | Manages platform accounts, drone document and feature catalogs, pilot licence classes, rating criteria, asset categories, and audit logs. Has read-only access to inspection reports and re-inspection verifications. |
| **Manager (`MANAGER`)** | Web Portal (Manager) | Reviews Partner Inspector applications and drone registrations, claims service requests, prepares VND quotations, uploads signed contracts, dispatches eligible crews, reviews and publishes technical reports, settles Inspector payouts after confirmed Customer settlement, and manages refunds. |
| **Inspector (`INSPECTOR`)** | Web Portal (Operations) | Registers and maintains owned drones, accepts or declines pending assignments and contacts Managers via **Need help?** when schedule changes arise, submits flight permits, executes field sessions, uploads evidence, reviews AI defect detections, verifies re-inspection defects with fresh evidence, and authors technical reports. |
| **Customer (`CUSTOMER`)** | Web Portal (Customer) and Mobile App (Android) | Registers buildings with airspace screening, creates one-time, recurring, or post-remediation re-inspection requests, accepts quotations, tracks inspection progress, reviews and accepts published reports, pays service fees via Sepay VietQR or VNPay, downloads payment notices and receipts, and rates Inspectors. |

Use the quick-start guide below to jump directly to the workflow for your task. Red numbered callouts (`❶`, `❷`, …) in each screenshot correspond directly to the numbered actions in that step.

| If you want to | Start with | Finish when |
| --- | --- | --- |
| Create a Customer account and add a building | Workflow 1 · Customer | The building appears as **Active** in **Assets**. |
| Onboard a Partner Inspector and register a drone | Workflow 2 · Applicant, Manager, Inspector | The Inspector account is approved and the drone appears in the active fleet. |
| Request, contract, deposit, and schedule an inspection | Workflow 3 · Customer, Manager | The signed contract and upfront deposit are verified and an eligible Inspector and drone are assigned. (Administrators configure the default deposit percentage in Workflow 9.) |
| Prepare and complete a field session | Workflow 4 · Inspector | The session is complete and **Field Evidence** is available. |
| Upload evidence and confirm findings | Workflow 5 · Inspector | The findings are confirmed and **Review & Submit** opens. |
| Submit, publish, and settle a report | Workflow 6 · Inspector, Manager, Customer | The report is published and Customer payment is confirmed and reconciled. |
| Disburse Inspector payouts and process refunds | Workflow 7 · Manager | Post-payment Inspector payout settlement or three-bucket refund allocation is recorded. |
| Schedule re-inspections, rate pilots, and track flight readiness | Workflow 8 · Customer, Inspector | Linked follow-up orders, pilot ratings, or upcoming flight schedules are updated. |
| Administer platform accounts, policies, and AI settings | Workflow 9 · Administrator | Commission rates, dispatch limits, AI auto-confirm thresholds, rating criteria, and user accounts are updated. |

### 3.2 Workflow 1: Set Up a Customer Account and Building

Use a mailbox you can access for verification. Have the building address, category and map location ready.

#### Customer registration and building setup

**Step 1 — Create your Customer account.**

From the public home page, select **Sign up**.

❶ Enter your name and email, set and confirm your password, and accept the terms.

❷ Select **Create account** to request the email code.

Enter the six-digit code, then sign in when the portal returns you to the login page.

![Customer registration form](assets/manual/wf1-02-customer-register.png)

*Figure 6.1 — Customer registration form.*

**Step 2 — Add the building.**

In **Assets**, select **New asset** and enter the name and category. Pin the building with **Pick on Google Maps**.

❶ Check the airspace result for the pin.

❷ Select **Xác nhận vị trí này** (Confirm this location), then save the building.

No-fly zones block confirmation. Restricted locations can be saved and require a permit for inspection flights.

![Building location and airspace result](assets/manual/wf1-03-airspace-map.png)

*Figure 6.2 — Building location and airspace result.*

**Step 3 — Verify the saved building.**

In **Assets**, select **Detail** on the building you added.

❶ Check that it is **Active** and the pinned location is correct.

![Saved Customer building details](assets/manual/wf1-06-customer-asset-detail.png)

*Figure 6.3 — Saved Customer building details.*

#### Find an update from a notification (optional)

**Step 4 — Open the linked request or inspection.**

❶ In the Customer portal, open **Notifications**.

❷ Select the alert for the request or inspection you want to follow.

![Customer notification linking to a work item](assets/manual/wf1-07-notifications-settings.png)

*Figure 6.4 — Customer notification linking to a work item.*

### 3.3 Workflow 2: Approve a Partner Inspector and Register a Drone

The applicant needs an email address, identity information and a pilot licence scan. The Manager needs a signed partner contract before approval. The Inspector can prepare the aircraft documents after account approval.

#### Applicant submits the application

**Step 1 — Apply as a Partner Inspector.**

On the Inspector sign-in page, select **Register as Inspector**.

❶ Enter your account details.

❷ Select **Tiếp tục** (Continue).

Complete the next two stages in the wizard to provide identity and licence information, upload the requested scan and finish email verification to submit the application.

![Partner Inspector application stages](assets/manual/wf2-01-inspector-apply.png)

*Figure 6.5 — Partner Inspector application stages.*

#### Manager reviews the application

**Step 2 — Record the signed contract and approve the applicant.**

Open **Inspector applications**, locate the applicant and select **Review application**. Verify the licence details and scan.

❶ Select **Upload signed contract** to attach the signed partner agreement.

❷ Select **Approve** once the scan is attached.

![Signed partner contract upload in the Inspector application](assets/manual/wf2-inspector-contract.png)

*Figure 6.6 — Signed partner contract upload in the Inspector application.*

#### Inspector submits the drone registration

**Step 3 — Open the registration form.**

Sign in as the approved Inspector and open **My drones**.

❶ Select **Register New Drone**.

![Opening the Register New Drone form](assets/manual/wf2-04-my-drones.png)

*Figure 6.7 — Opening the Register New Drone form.*

**Step 4 — Submit the aircraft and supporting documents.**

❶ Enter the aircraft details, select its capabilities and attach the requested photos and documents. Check the requirements shown for registration, proof of ownership and technical inspection.

❷ Select **Submit Application** and check that the application is awaiting review.

![Drone registration form and submit action](assets/manual/wf2-05-drone-register-form.png)

*Figure 6.8 — Drone registration form and submit action.*

#### Manager reviews the drone registration

**Step 5 — Approve the drone application.**

❶ Open **Drone registrations** as Manager.

❷ Find the pending aircraft and open **Review application**.

Check the documents before approving the application. After approval, the Inspector can verify the aircraft in **My drones → Active Fleet**.

![Manager drone registration queue](assets/manual/wf2-02-review-queue.png)

*Figure 6.9 — Manager drone registration queue.*

### 3.4 Workflow 3: Request, Quote, Contract and Dispatch an Inspection

Start with an active building in the Customer portal. Use the same request when switching between Customer and Manager. (Platform Administrators configure default deposit and commission percentages once in Workflow 9; an accepted quotation locks those terms for its contract.)

#### Customer submits the request

**Step 1 — Create a service request.**

Open **Service requests → New service request**.

❶ Select the building and inspection frequency. Set the first date at least 20 days ahead and complete the recurring schedule fields if shown.

❷ Select **Submit service request** and confirm the new request appears in the list.

![Building, schedule and submit controls for a service request](assets/manual/wf3-02-cus-new-request.png)

*Figure 6.10 — Building, schedule and submit controls for a service request.*

#### Manager claims the request and prepares the quotation

**Step 2 — Claim the new request.**

Open **Service requests** as Manager.

❶ Select **Claim request** on the new request.

![Claim action for an open service request](assets/manual/wf3-claim.png)

*Figure 6.11 — Claim action for an open service request.*

**Step 3 — Clarify the scope if needed.**

❶ In **Messages**, select the **Customer** tab and open the request thread.

❷ Ask about the inspection scope or proposed schedule. The Customer replies in the same request thread from the **Manager** tab in **Messages**.

![Order Chat for a Customer request](assets/manual/wf3-04-mgr-messages.png)

*Figure 6.12 — Order Chat for a Customer request.*

**Step 4 — Issue the quotation.**

Open the claimed request. Enter the scope, dates and price.

❶ Select **Configure checkpoints** if the inspection scope needs changes.

❷ Select **Save quote** to send it for Customer review.

![Manager quotation form and save action](assets/manual/wf3-prepare.png)

*Figure 6.13 — Manager quotation form and save action.*

#### Customer accepts the quoted terms

**Step 5 — Accept the current quotation.**

Open **Review quote** on the same request. Check the scope, date and price.

❶ Select **Accept quote** and confirm.

![Customer quotation acceptance](assets/manual/wf3-accept-quote.png)

*Figure 6.14 — Customer quotation acceptance.*

#### Manager records the contract and dispatches the team

**Step 6 — Record the signed contract.**

After both parties sign, open **Record contract** in the request workspace.

❶ Confirm **Signed scan recorded** and **Download signed contract** once the executed agreement PDF is attached (on pending contracts, use **Choose signed contract scan** and **Upload signed scan** or **Replace signed scan**).

❷ Confirm the **Contract deposit** percentage and upfront amount summary shown below the signed contract panel before moving to partner dispatch.

![Manager uploads the signed agreement](assets/manual/wf3-contract.png)

*Figure 6.15 — Manager records the signed agreement and upfront contract deposit summary.*

**Step 7 — Filter eligible partner crews and assign the Inspector and drone.**

Open **Assign team** after the contract and upfront deposit are recorded. Review the planned flight window under **Scheduled flight & assignment** and match qualified airframes and pilots:

❶ Open **Filters** to narrow available pairs by qualification match, aircraft altitude ceiling, drone capabilities, or Inspector rating.

❷ Choose **Select** beside an eligible Inspector and drone pair, then confirm assignment for the scheduled occurrence. Check the assigned team and flight window before continuing to **Accept mission** in Workflow 4.

![Selecting an eligible partner Inspector and drone](assets/manual/wf3-partners-match.png)

*Figure 6.16 — Filtered partner Inspector and drone selection showing eligible matches.*

#### View the scheduled inspection as a Customer (optional)

**Step 8 — Verify the upfront deposit and open the scheduled inspection.**

❶ In the same Customer request, confirm that the status banner shows **Contract deposit verified** (with direct **Messages** access to coordinate with the Manager).

❷ Review the **Deposit 30% paid** badge on the **Scheduled inspection** table, then open the scheduled occurrence once dispatched.

![Scheduled request and verified contract deposit](assets/manual/wf3-07-cus-quote-review.png)

*Figure 6.17 — Scheduled request showing verified contract deposit status and scheduled occurrence.*

### 3.5 Workflow 4: Accept a Mission and Complete Field Work

Use the assigned Inspector account. Have the flight permit ready and confirm that it covers the assigned aircraft and planned flight window.

#### Inspector accepts and prepares the mission

**Step 1 — Open and accept the assigned mission.**

In **Inspections**, open the assigned building and date.

❶ Select **Accept mission** when a response is pending.

If you cannot take the assignment, select **Decline mission** and give a reason.

![Inspector accepts a pending assignment](assets/manual/wf4-accept-mission.png)

*Figure 6.18 — Inspector accepts a pending assignment.*

**Step 2 — Confirm site access if needed.**

Open **Messages** from the Inspector portal sidebar or the inspection workspace header.

❶ Select the **Customer** or **Manager** tab and choose the matching conversation thread.

❷ Confirm the linked building inspection in the context selector at the top right of the chat panel.

❸ Attach access pass instructions or type arrival coordinates in the message composer and select **Send**.

![Inspector message composer for the selected inspection](assets/manual/wf4-site-access.png)

*Figure 6.19 — Inspector Messages workspace for site access coordination.*

**Step 3 — Upload and save the flight permit.**

Open **Flight Permit** while the inspection is scheduled.

❶ Enter the **Permit number**, **Issuing authority**, and validity window (**Valid from** and **Valid to**).

❷ Select **Choose permit file** (PDF, PNG, JPG, or WEBP, up to 25 MB). To update an existing permit later, open **Replace permit** on the saved permit card and select **Choose replacement permit file**.

❸ Select **Save flight permit**. If a drone change or reschedule resets the permit, upload and save a replacement.

*Alternative:* If you cannot secure a valid permit or need to reschedule before field work, select **Need help?** in the workspace header to notify the assigned Manager in **Partner Chat** (see Figure 6.71).

![Flight Permit form with metadata inputs, file upload, and save button](assets/manual/wf4-permit-form.png)

*Figure 6.20 — Flight Permit metadata, file upload, and save controls.*

#### Inspector completes the field session

**Step 4 — Complete pre-flight checks.**

❶ Select **Pre-flight Check** in the progress bar.

❷ Verify and tick each item under **Required checks**, along with any applicable optional items below.

*Note:* Use **Check all** only after verifying every item it will mark.

![Required pre-flight checks and checklist controls](assets/manual/wf4-05-ins-preflight.png)

*Figure 6.21 — Required pre-flight checks and checklist controls.*

**Step 5 — Start the field session.**

Record any site observations under **Pre-flight note**.

❶ Select **Start session & Continue to Flight** after completing the checks.

![Start action at the end of pre-flight checks](assets/manual/wf4-start-session.png)

*Figure 6.22 — Start action at the end of pre-flight checks.*

**Step 6 — Record and finish a flight.**

In **Flight Operation**, record telemetry with **SmartDroneHub** if connected. With telemetry active, select **Complete flight** after each sortie. Continue to **Post-flight & Items** after the final sortie.

❶ Use **Choose log** if you need to import a supported flight log. The control is shown here after session closure.

![Flight log import after the session closes](assets/manual/wf4-06-ins-flightsession.png)

*Figure 6.23 — Flight log import after the session closes.*

**Step 7 — Complete post-flight checks and close the session.**

❶ Verify that **Post-flight & Items** is the active workspace step.

❷ Complete the **Post-flight completion checklist** and mark the **Target Building Inspection Items** you verified.

Select **Complete session & Continue to Evidence** (or **Save changes & Continue to Evidence** if updating checklists on a completed field session). Supply a reason if the app prompts for an explanation of remaining items. If field work cannot continue, use **Abort session** and record why.

![Post-flight stage and building inspection items](assets/manual/wf4-07-ins-postflight.png)

*Figure 6.24 — Post-flight stage and building inspection items.*

#### Manager checks the recorded field work

**Step 8 — Audit the permit and flight record.**

❶ Open **Field & Evidence Audit** in the Manager inspection workspace.

❷ Check the recorded **Flight Permit** and expand **Flight report** to review the flight details.

![Manager audit of the permit and flight record](assets/manual/wf4-08-mgr-audit.png)

*Figure 6.25 — Manager audit of the permit and flight record.*

### 3.6 Workflow 5: Upload Evidence and Confirm Findings

Use the assigned Inspector account and the same inspection as in Workflow 4. Have the photos or MP4 files available. Complete field work before confirming findings.

#### Inspector records evidence and findings

**Step 1 — Upload the inspection captures.**

❶ In **Field Evidence**, select **Choose files** and then **Upload**. Photos may be up to 10 MB and MP4 videos up to 2 GB.

❷ Verify that the files appear in the evidence register. Wait for video processing before checking playback.

![Evidence upload and registered captures](assets/manual/wf5-01-ins-evidence.png)

*Figure 6.26 — Evidence upload and registered captures.*

**Step 2 — Run detection on the uploaded images.**

❶ In **Defect Findings**, select **Analyze all images** to run detection on eligible photos.

*Optional:* When findings are present, select **Draft all notes** if you want suggested notes for them. Review the evidence yourself before accepting a detection or an AI-drafted note.

![Batch detection and note drafting controls](assets/manual/wf5-02-ins-findings-toolbar.png)

*Figure 6.27 — Batch detection and note drafting controls.*

**Step 3 — Decide each suggested finding.**

❶ Turn on **Show detected regions** to compare the marked region with the evidence photo.

❷ Choose a decision for the finding: select **Confirm** when supported by the evidence, **Edit / Change defect** to adjust the label or severity, or **Remove** if the suggestion is not supported.

*Optional:* Use **Draft note with AI** before confirming when you want a suggested technical note, and review the text before saving.

![Evidence, suggested note and finding decision](assets/manual/wf5-03-ins-findings-card.png)

*Figure 6.28 — Evidence, suggested note and finding decision.*

**Step 4 — Confirm the findings baseline.**

❶ Review confirmed findings marked **Included in report** under **Inspector findings** (use **Edit** or **Remove** if adjustments are needed while unsubmitted). If any **Unconfirmed** suggestions remain, resolve or remove them first, or acknowledge if no findings were observed.

❷ Once field work is complete and at least one evidence item is active, select **Continue to Report** to open **Review & Submit**.

![Confirmed findings baseline and navigation to Review & Submit](assets/manual/wf5-04-ins-findings-confirm.png)

*Figure 6.29 — Confirmed findings baseline and navigation to Review & Submit.*

### 3.7 Workflow 6: Submit, Publish and Pay for the Report

Before submitting the report, confirm the findings for the inspection.

#### Inspector submits the report

**Step 1 — Review and submit the report.**

In **Review & Submit**, check the findings and flight operations previews. Review the AI summary against the evidence.

❶ Select **Submit for review**, then **Confirm and Submit**. Verify that the report is **Submitted**.

If the Manager returns it, address the reason, review the revised report and submit it again.

![Inspector submission action in the report preview](assets/manual/wf6-submit-report.png)

*Figure 6.30 — Inspector submission action in the report preview.*

#### Manager reviews and publishes the report

**Step 2 — Review and publish the submitted report.**

Open the submitted report from **Inspections → Report Decision** and check it against the evidence.

❶ Approve and publish the report directly to the Customer with **Approve report**, or return it with **Return with reason**.

![Manager report decision controls](assets/manual/wf6-decision.png)

*Figure 6.31 — Manager report decision controls.*

#### Customer accepts the report and pays

**Step 3 — Open the published report.**

In the Customer portal, open **Inspections**.

❶ Use the search box, status filter dropdown, and sort controls to locate inspections ready for acceptance or payment.

❷ Select an inspection row marked **Published** and open its **Inspection Report** tab to review the deliverable.

![Customer inspections list with the published report](assets/manual/wf6-04-cus-inspections.png)

*Figure 6.32 — Customer inspections list with published reports.*

**Step 4 — Accept the published report.**

❶ Select **File a dispute / Request clarification** if a published finding needs revision before acceptance.

❷ Otherwise select **Accept Report**, then **Confirm & Accept Report** to unlock payment.

![Customer accepts the published report](assets/manual/wf6-accept-report.png)

*Figure 6.33 — Customer accepts the published report.*

**Step 5 — Pay the service fee.**

Open **Service Payment** after accepting the report. Check **Amount to pay** before selecting a payment option; this amount deducts the confirmed deposit from the agreed contract total (for example, on an `8,000,000 VND` contract with a paid `25%` deposit of `2,000,000 VND`, the remaining amount to pay is `6,000,000 VND`). Select **Download payment notice (PDF)** if you need a copy beforehand.

❶ Choose **Pay with VietQR (Sepay)** or **Pay with VNPay** and follow the gateway instructions.

![Payment options after report acceptance](assets/manual/wf6-pay-options.png)

*Figure 6.34 — Payment options after report acceptance.*

**Step 6 — Verify payment.**

❶ Check **Payment confirmed** and verify the recorded gateway method and order reference.

❷ Select **Download payment receipt (PDF)** if you need a copy.

![Confirmed Customer payment and receipt download](assets/manual/wf6-05-cus-report-pay.png)

*Figure 6.35 — Confirmed Customer payment and receipt download.*

#### Look up a past payment as a Customer (optional)

**Step 7 — Find the payment record.**

Open **Payment history** in the Customer portal to audit deposits and settlements.

❶ Review the **Contract deposits (upfront)** register for deposit method, confirmed timestamp, and gateway reference (scroll down for **Flight settlements**).

❷ Use **View receipt**, **Download**, or **Open contract** on any row to retrieve official payment proof or jump back to the signed agreement.

![Customer payment history and deposit receipt actions](assets/manual/wf6-06-cus-finance.png)

*Figure 6.36 — Customer payment history and deposit receipt actions.*

#### Reconcile an inspection payment as a Manager (optional)

**Step 8 — Check payment against the inspection invoice.**

❶ Open **Customer Settlement** in the Manager inspection workspace.

❷ Compare the recorded acceptance and **Customer paid** summary against **Service invoice** and use **Download receipt (PDF)** when reconciling bank or gateway records.

![Manager view of Customer settlement and invoice details](assets/manual/wf6-07-mgr-settlement.png)

*Figure 6.37 — Manager view of Customer settlement and invoice details.*

**Step 9 — Reconcile the same payment in the ledger.**

Open **Revenue & payments** in the Manager portal.

❶ Use the **Type** filter across `All types`, `Contract deposits (30%)`, and `Remaining settlements`, alongside status or method dropdowns, to isolate specific cash inflows.

❷ Inspect **Collected** cash, **Platform commission** (`15%` calculated on remaining settlements), and row action icons to view receipts or open linked transaction details.

![Manager revenue ledger and per-inspection transactions](assets/manual/wf6-08-mgr-finance-history.png)

*Figure 6.38 — Manager revenue ledger with Type filter and transaction breakdown.*

### 3.8 Workflow 7: Settle Inspector Payouts, Process Refunds and Reconcile Revenue

Use these Manager operations after Customer settlement confirms payment, or when an inspection must be cancelled with a partial or full refund. All payouts, three-bucket refunds, and receivable recoveries remain strictly commission-based on contract values. Open **Inspector payouts** in the Manager portal to review eligible totals, filter payout batches, and click **Details** on any row to verify transfer status.

**Step 1 — Disburse an eligible Inspector payout via SePay VietQR.**

Open **Inspector Payout** (Step 3 in **Inspection review**) once Customer payment is verified. Customer settlement must be **PAID** before payout disbursement unlocks.

❶ Verify **Payout breakdown** (`Contract value`, `Platform commission (15%)`, **Inspector net payout**) and confirm **Recipient bank account** details.

❷ Select **Pay Inspector via SePay (VietQR)** when ready to disburse the partner Inspector net share (or use **Continue to Customer Settlement** to review Customer payment details).

![Manager Inspector payout breakdown and VietQR disbursement button](assets/manual/wf6-payout.png)

*Figure 6.39 — Manager Inspector payout breakdown and VietQR disbursement control.*

**Step 2 — Verify the settled Inspector payout reference.**

After disbursement completes, confirm the settled payout record on the same workspace step.

❶ Confirm step progress shows **Inspector Payout** completed.

❷ Confirm **Contract value**, **Platform commission (15%)**, **Inspector net payout**, bank account fields, and the recorded payout reference (`Ref: ...`) under **Inspector payout settled**.

![Manager workspace Inspector Payout breakdown and bank transfer confirmation](assets/manual/wf7-03-mgr-payout-ws.png)

*Figure 6.40 — Workspace Inspector Payout breakdown and bank transfer reference.*

**Step 3 — Process a three-bucket cancellation refund or recover a receivable.**

When a settled or deposit-backed mission must be cancelled or refunded from **Customer Settlement**, select **Refunds & adjustments** to open the refund workflow.

❶ Review the **Customer paid** amount, payment method, and **Total paid** summary banner at the top of the modal.

❷ Enter **Refund amount (per contract)**, select **Reason code** and **Service stage**, record **Inspector receivable plan** and **Platform absorbed plan** allocations where applicable, and select **Initiate refund**.

![Manager three-bucket refund allocation modal](assets/manual/wf7-02-mgr-refund-3bucket.png)

*Figure 6.41 — Three-bucket cancellation refund and receivable allocation modal.*

### 3.9 Workflow 8: Schedule Re-Inspections, Rate Inspectors and Manage Flight Readiness

After settling an inspection or preparing upcoming partner assignments, Customers and Inspectors use these post-settlement and scheduling tools to maintain audit continuity and fleet readiness. When registering a new airframe from **My drones**, Inspectors can also select **Scan Photo or PDF** to auto-fill drone specs from official certificates, or open **Settings → Pilot Profile & Contract** to check their active partner agreement and renew licence scans.

**Step 1 — Schedule a post-remediation re-inspection after Customer settlement.**

After completing site repairs, open **Service Payment** on a settled inspection with confirmed defects and select **Schedule Re-inspection** in the **Post-Remediation Re-inspection** card. Web and Mobile interfaces warn when a **Resolved** verdict expires within 14 days so another follow-up can be scheduled cleanly if needed.

❶ Verify that the dialog links to the source inspection record cleanly.

❷ Select one-time or recurring cadence, pick an **Inspection date** honoring the platform minimum lead-time rule (20 days by default), and select **Submit service request**.

![Customer post-remediation re-inspection request modal](assets/manual/wf8-01-schedule-reinspection.png)

*Figure 6.42 — Post-remediation re-inspection request linked to a settled inspection.*

**Step 2 — Rate Inspector performance across platform criteria.**

On the same settled inspection workspace, select **Rate Inspector** (or **Edit rating** within the 7-day edit window) to submit a Customer quality evaluation.

❶ Rate **Overall** satisfaction together with active platform criteria such as **Communication**, **Professionalism**, and **Evidence & report**.

❷ Enter optional written feedback and select **Submit rating** (Managers rate timeliness, technical accuracy, and SOP safety separately).

![Customer Inspector rating modal with dynamic criteria](assets/manual/wf8-02-rate-inspector.png)

*Figure 6.43 — Customer Inspector rating dialog displaying Admin-configured criteria.*

**Step 3 — Monitor upcoming partner flights on the Inspection Schedule calendar.**

Open **Inspection Schedule** from the Inspector portal sidebar to review scheduled missions across time horizons.

❶ Switch between **Month**, **Week**, **Day**, and **Year** calendar views or select **+ Today** to return to the current date.

❷ Click any scheduled inspection block on the calendar grid to inspect flight windows or open the inspection workspace directly.

![Inspector Monthly schedule calendar](assets/manual/wf8-03-ins-schedule-calendar.png)

*Figure 6.44 — Inspector schedule calendar showing upcoming field missions.*

### 3.10 Workflow 9: Administer Platform Accounts, Policies, AI Thresholds and Ratings

Platform Administrators govern user access, global financial rates, operational lead-time limits, AI Vision auto-confirm rules, and rating criteria from the Admin portal.

| Admin Screen or Tab | Configurable Controls | Default or Constraint |
| --- | --- | --- |
| **Platform accounts** | Provision new operators (**+ New account**), search directory, toggle role and access status | Strict 4-role separation across **ADMIN**, **MANAGER**, **CUSTOMER**, and **INSPECTOR** |
| **Finance & Commission** | **Contract Deposit Rate (%)** and **Commission Rate (%)** with live **Sample Settlement Breakdown** | Default `30%` deposit and `15%` commission; locked per accepted quotation |
| **Operations & Dispatch** | Assignment acceptance timeout (hours), scheduling minimum lead time (days), API timeout | Defaults: `24` hours acceptance window, `20` days min lead time, `120` seconds API timeout |
| **AI & Model Performance** | **AI Auto-Confirm Threshold** slider and toggle; confidence distribution telemetry | `50%` to `100%` range (default `70%`); monitors per-model acceptance metrics |
| **Inspector Ratings** | Rater-scoped sub-criteria for **Customer** and **Manager** evaluations | Toggle active state, reorder display, or keep at least one active criterion per role |

**Step 1 — Monitor platform metrics and live service status telemetry.**

Open **Dashboard** in the Admin portal to review global operational health.

❶ Track **Active users**, **Pending MF1 reviews**, **AI detections this month**, and cumulative **Platform volume**.

❷ Check live service status indicators for backend services, AI Vision inference, object storage, and flight telemetry readiness before approving policy changes.

![Admin Platform overview KPIs and Service Status telemetry](assets/manual/wf9-01-adm-dashboard.png)

*Figure 6.45 — Administrator Dashboard showing platform KPIs and Service Status cards.*

**Step 2 — Configure deposit rate and platform commission.**

Open **Platform settings → Finance & Commission**.

❶ Review or adjust **Contract Deposit Rate (%)** and **Commission Rate (%)**.

❷ Verify the live **Sample Settlement Breakdown** preview for a reference order, then select **Save Rates** to apply changes prospectively to newly issued quotations.

![Admin Finance & Commission policy settings](assets/manual/wf9-02-adm-finance-settings.png)

*Figure 6.46 — Finance & Commission tab with deposit rate, commission rate, and live settlement breakdown.*

**Step 3 — Tune AI auto-confirm threshold and inspect model confidence metrics.**

Open **Platform settings → AI & Model Performance** (after reviewing **Operations & Dispatch** and **Inspector Ratings** tabs as needed).

❶ Enable **AI Auto-Confirm Threshold**, move the slider (`50%` to `100%`, default `70%`), and select **Save threshold**.

❷ Review **AI Model Performance & Confidence** acceptance rates across confidence bands and defect classes to decide whether auto-confirm sensitivity should be raised or lowered.

![Admin AI & Model Performance threshold and telemetry dashboard](assets/manual/wf9-04-adm-ai-settings.png)

*Figure 6.47 — AI & Model Performance threshold configuration and detection breakdown.*

**Step 4 — Provision and manage user accounts across platform roles.**

Open **Platform accounts** in the Governance section.

❶ Select **+ New account** to provision new internal operator accounts (**ADMIN** or **MANAGER**) or customer accounts.

❷ Search by name or email, filter by role or account status, and select **Manage** on any directory row to inspect details or adjust account access.

![Admin Platform accounts directory and provisioning controls](assets/manual/wf9-06-adm-platform-accounts.png)

*Figure 6.48 — Platform accounts directory showing role filters and provisioning controls.*

### 3.11 Customer Mobile App

Use the Customer account from Workflow 1. A Manager or Inspector uses the web portal for assigned duties. The mobile actions below follow the same inspection record as the web portal.

**Step 1 — Sign in on mobile.**

❶ Enter your Customer email and password, then review the sign-in fields.

❷ Select **Sign in** to open the Customer home screen, or use **Forgot password?** if needed.

![Sign in on mobile](assets/manual/mob-login.png)

*Figure 6.49 — Customer sign-in on the mobile app.*

**Step 2 — Find work that needs attention.**

❶ Review the KPI cards on the home dashboard to see active assets, in-progress work, and settled fees.

❷ Open a record under **Recent inspections & fees** or tap **Payment & Finance History** above it to audit receipts.

![Find work that needs attention](assets/manual/mob-home.png)

*Figure 6.50 — Find work that needs attention.*

**Step 3 — Open the building list.**

❶ Use the search box and status chips (**All**, **Active**, **Pending review**, **Inactive**) to filter buildings.

❷ Select a building card from the list (or tap **+ Register asset** in the bottom-right corner to add a new building).

![Open the building list](assets/manual/mob-assets.png)

*Figure 6.51 — Open the building list.*

**Step 4 — Check a building record.**

❶ Review the building summary and use **Edit asset** or **Retire asset** when changes are allowed.

❷ Inspect **Asset documents** or tap **Upload document** to manage attached files.

![Check a building record](assets/manual/mob-asset-detail.png)

*Figure 6.52 — Check a building record.*

**Step 5 — Review service requests.**

❶ Use the search field and stage chips to filter commercial requests by status.

❷ Select a request card to check progress (or tap **+ New service request** at the bottom right to create a request).

![Review service requests](assets/manual/mob-requests.png)

*Figure 6.53 — Review service requests.*

**Step 6 — Prepare a new service request.**

❶ Choose the active building, schedule type (**One-time** or **Recurring**), preferred date, hours, and scope.

❷ Tap **Confirm** to submit the request so the Manager can prepare a quotation.

![Prepare a new service request](assets/manual/mob-new-request.png)

*Figure 6.54 — Prepare a new service request.*

**Step 7 — Review the quotation.**

❶ Review the current **Quotation** window and per-inspection fee summary.

❷ Open **Order Chat** to ask commercial questions or confirm changes with the Manager.

![Review the quotation](assets/manual/mob-request-detail.png)

*Figure 6.55 — Review the quotation.*

**Step 8 — Send a request message.**

❶ Read recent messages in the **Order Chat** thread.

❷ Enter your question at the bottom composer and tap the send button.

![Send a request message](assets/manual/mob-request-chat.png)

*Figure 6.56 — Send a request message.*

**Step 9 — Find the scheduled inspection.**

❶ Use the search bar and stage filters (**All**, **In progress**, **Report ready**) to locate an occurrence.

❷ Select the matching inspection card to view field progress or its published report.

![Find the scheduled inspection](assets/manual/mob-inspections.png)

*Figure 6.57 — Find the scheduled inspection.*

**Step 10 — Follow inspection progress.**

❶ Check **Inspection lifecycle** milestones from dispatch through Manager review and publication.

❷ Review **Field sessions** notes once completed (and scroll to **Captured evidence** below).

![Follow inspection progress](assets/manual/mob-inspection-detail.png)

*Figure 6.58 — Follow inspection progress.*

**Step 11 — Open the published report.**

❶ Check the published report version and tap **Download official PDF** for the signed deliverable.

❷ Review the **AI Executive Summary** before accepting the report or requesting clarification.

![Open the published report](assets/manual/mob-inspection-report.png)

*Figure 6.59 — Open the published report.*

**Step 12 — Open payment and receipt actions.**

❶ Review the **Service invoice** breakdown (`Contract total`, `Deposit paid (30%)`, **Total paid**) and tap **Receipt PDF** once paid.

❷ Confirm **Payment confirmed!** status, then tap **Download official PDF** or **Request Re-inspection** when needed (and rate the Inspector below when active).

![Open payment and receipt actions](assets/manual/mob-inspection-settlement.png)

*Figure 6.60 — Open payment and receipt actions.*

**Step 13 — Open Payment & Finance History and download deposit receipts.**

❶ Review a **Contract deposits** card showing the upfront 30% **Sepay (VietQR)** payment reference and confirmed timestamp.

❷ Tap **Download deposit receipt** or **Open contract** directly (scroll down for **Flight settlements**).

![Customer mobile Payment & Finance History](assets/manual/mob-finance-history.png)

*Figure 6.61 — Customer mobile Payment & Finance History and deposit receipt actions.*

**Step 14 — Open a notification.**

❶ Toggle **Unread only** to focus on unacknowledged system alerts.

❷ Tap a notification card to jump directly to the referenced request or inspection.

![Open a notification](assets/manual/mob-notifications.png)

*Figure 6.62 — Open a notification.*

**Step 15 — Manage your account settings.**

❶ Update **Language** and **Appearance** preferences under **Preferences**.

❷ Use **Security** options to change your password, sign out all devices, or tap **Sign out**.

![Manage your account settings](assets/manual/mob-profile.png)

*Figure 6.63 — Manage your account settings.*

### 3.12 Web Lookup and Recovery

Use these screens to recover a workflow or find records after the main handoff. Match the record and role before taking any action (use Workflow 1 Step 3 to inspect building details and Workflow 6 Step 7 to look up Customer deposit and settlement receipts).

**Step 1 — Resolve a question about the requested scope.**

❶ Switch between **Manager** and **Inspector** tabs and choose the relevant conversation thread.

❷ Review past updates and send follow-up details or attachments in the message panel.

![Resolve a question about the requested scope](assets/manual/cus-messages.png)

*Figure 6.64 — Resolve a question about the requested scope.*

**Step 2 — Find the partner record.**

❶ Filter partner Inspectors by search text, **License class**, **License status**, or **Onboarding** status.

❷ Check flight experience and license validity in the roster table or open **Pilot profile**.

![Find the partner record](assets/manual/mgr-partner-inspectors.png)

*Figure 6.65 — Find the partner record.*

**Step 3 — Check a scheduled or settled inspection.**

❶ Use the search box, status dropdown, and sort control to filter inspection occurrences.

❷ Inspect the **STAGE** progress, **PLATFORM FEE** commission summary (`15%`), and **ACTION** menu to review deliverables, settlement, or dispatch actions.

![Check a scheduled or settled inspection](assets/manual/mgr-inspections.png)

*Figure 6.66 — Check a scheduled or settled inspection.*

**Step 4 — Review the aircraft documentation catalog.**

❶ Open the **Drone Documents** tab under **Drone & Flight config** (use **+ Add Document** to define new types).

❷ Review each document code, **REQUIREMENT** (`Required` or `Optional`), and **STATUS** (`Active` or `Inactive`).

![Review the aircraft documentation catalog](assets/manual/adm-flight-config-documents.png)

*Figure 6.67 — Review the aircraft documentation catalog.*

**Step 5 — Inspect the configured licence classes.**

❶ Open the **UAV License Classes** tab (use **+ Add license class** to configure a new class).

❷ Check class names, regulatory descriptions, and active status before partner onboarding or dispatch checks.

![Inspect the configured licence classes](assets/manual/adm-license-classes.png)

*Figure 6.68 — Inspect the configured licence classes.*

**Step 6 — Find authorized asset categories.**

❶ Filter asset categories by search text, checkpoint status, or sort order.

❷ Review category codes and default checkpoint counts, or click **Manage** to inspect category rules.

![Find authorized asset categories](assets/manual/adm-asset-catalog.png)

*Figure 6.69 — Find authorized asset categories.*

**Step 7 — Review audit activity.**

❶ Filter logs by actor or target query, **Action**, **Outcome**, or **Time range**.

❷ Scan the chronological audit table to verify who performed an action and whether it succeeded.

![Review audit activity](assets/manual/adm-audit-logs.png)

*Figure 6.70 — Review audit activity.*

**Step 8 — Request Manager support when a flight permit needs attention.**

❶ Check the **Flight permit** details (**Permit Number**, **Issuing Authority**, **Permitted Drone Serial**, **Validity Window**, and **Uploaded File**), or use **View permit document** and **Replace permit** to inspect or update the file.

❷ If a valid permit cannot be obtained for the scheduled window or the assignment needs reassignment, select **Need help?** in the workspace header, choose an urgency level and reason, and send the message to open **Partner Chat** with the assigned Manager.

![Inspection workspace Flight Permit panel and Need help button](assets/manual/ins-ws-permit.png)

*Figure 6.71 — Flight Permit summary panel and Need help escalation action.*
