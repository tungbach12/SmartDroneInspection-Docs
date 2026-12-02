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
| 2 | Project Backlog | Twenty-four features (FE-01 to FE-24) covering the four operational flows and the platform administration tasks described in Section 3. |
| 3 | Source Codes | Four component repositories: Spring Boot backend (SmartDroneInspection-Backend: https://github.com/tungbach12/SmartDroneInspection-Backend), React web portal (SmartDroneInspection-Frontend: https://github.com/tungbach12/SmartDroneInspection-Frontend), Flutter Customer mobile app (SmartDroneInspection-Mobile: https://github.com/tungbach12/SmartDroneInspection-Mobile), and documentation set (SmartDroneInspection-Docs: https://github.com/tungbach12/SmartDroneInspection-Docs). |
| 4 | Database Script(s) | Forward-only Flyway migration scripts building the PostgreSQL 17 release schema. See Report 4, Section 2 for the database architecture and physical schema. |
| 5 | Final Report Document | Capstone Reports 1 to 7 exported against the official university templates. |
| 6 | Test Cases Document | `Report5_Test Report.xlsx` (version 3.31, 24 feature sheets, 83 active verified cases with 100.00% Round 3 pass rate, 0 N/A) and `Report5_Unit Test.xlsx` (version 1.0, 14 functional unit-test sheets and 202 traced JUnit 5 cases), backed by Report 5, Section 5. |
| 7 | Defects List | Defect log tracking resolved defect `DEF-01` (mobile role enum cleanup) and open tooling defect `DEF-02` (older E2E runner path). |
| 8 | Issues List | Known operational boundaries and out-of-scope items documented in Report 3, Section 3.26. |
| 9 | Slide | Final defence presentation deck covering architecture, live demonstration flows, and verification metrics. |

## 2. Installation Guides

Follow the hardware, software, and component setup instructions below to clone, configure, and run the complete SmartDroneInspection stack locally.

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
| Version Control | Git | Clones the four sibling component repositories before local container and client setup. |
| Container Runtime | Docker Engine 27+ with Docker Compose v2 | Runs PostgreSQL 17, MinIO, FastAPI YOLO11s, SmartDroneHub, and the backend API service. |
| Java Development Kit | Eclipse Temurin Java 21 (LTS) | Required to build and run the backend service and verification suite. |
| Relational Database | PostgreSQL 17 with vector search support | Stores platform operational data and knowledge-retrieval embeddings. |
| Object Storage | MinIO (Docker Compose image) | S3-compatible storage hosting inspection photos, chunked video, permits, and signed contracts in `inspection-evidence`. |
| Node.js Runtime | Node.js 22+ and npm 10+ | Runs the React 19 + TypeScript + Vite web portal development server and Vitest suite. |
| Mobile SDK | Flutter 3.x and Android SDK (API 34+) | Builds and runs the Customer-only Android mobile application. |
| AI Vision Service | Python 3.11 with FastAPI and Ultralytics YOLO11s | Runs automated building-defect detection (`crack`, `leakage`, `abscission`, `corrosion`, `bulge`). |
| Web Browser | Google Chrome or Microsoft Edge (Evergreen) | Desktop browser for the four role-scoped web portals. |

### 2.2 Installation Instruction

Clone the four sibling repositories into one parent workspace folder before running the component setup steps below:

```bash
git clone https://github.com/tungbach12/SmartDroneInspection-Backend.git
git clone https://github.com/tungbach12/SmartDroneInspection-Frontend.git
git clone https://github.com/tungbach12/SmartDroneInspection-Mobile.git
git clone https://github.com/tungbach12/SmartDroneInspection-Docs.git
```

#### 2.2.1 Backend and Infrastructure (Docker Compose & Spring Boot)

1. Open a terminal inside `SmartDroneInspection-Backend`.
2. Copy `.env.example` to `.env` (`cp .env.example .env` on Linux or macOS; `Copy-Item .env.example .env` in Windows PowerShell) and configure the required runtime variables:
   - **Database and storage:** review `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_PORT` (`5433` on host by default to avoid native port conflicts), and `MINIO_ROOT_USER`, `MINIO_ROOT_PASSWORD`, `MINIO_BUCKET`.
   - **JWT and session keys:** generate 256-bit Base64 secrets (`openssl rand -base64 32`) for `AUTH_JWT_SECRET` and `AUTH_REFRESH_TOKEN_PEPPER`, and verify `AUTH_ALLOWED_ORIGINS` includes http://localhost:3000.
   - **Initial Administrator bootstrap:** set `AUTH_BOOTSTRAP_ENABLED=true` together with `AUTH_BOOTSTRAP_EMAIL` and `AUTH_BOOTSTRAP_PASSWORD` on first launch so the initial Administrator account is created automatically.
   - **Optional sandboxes and AI fallback:** add `SEPAY_*`, `VNPAY_*`, or `COMPATIBLE_VISION_*` credentials only when testing live payment webhooks or remote Vision fallback.
3. Start the full backend stack:

```bash
docker compose up -d --build
```

4. Check container status with `docker compose ps` and open `http://localhost:8080/actuator/health`. Wait until the endpoint returns `{"status":"UP"}` before connecting the web or mobile clients.

#### 2.2.2 Database Setup & Verification

PostgreSQL 17 with vector search starts automatically inside Docker Compose. During backend startup, the platform applies release database setup and seeds baseline reference data automatically. To verify database setup locally, start Docker Engine and run the backend verification suite from the backend directory. Run `./mvnw test` on Linux or macOS, or `.\mvnw.cmd test` in Windows PowerShell.

#### 2.2.3 Web Portal (React & Vite)

1. Open a terminal in `SmartDroneInspection-Frontend`.
2. Install packages and launch the development server:

```bash
npm ci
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

Sign in to http://localhost:3000 using the `AUTH_BOOTSTRAP_EMAIL` and `AUTH_BOOTSTRAP_PASSWORD` credentials configured in `.env`. Change the initial password immediately and confirm that **Platform accounts** opens.

| Symptom | Likely Cause | Recommended Resolution |
| --- | --- | --- |
| Backend fails to start | Failing dependency health check or missing environment variable | Run `docker compose logs backend` to verify database connectivity, mail configuration, and required secrets. |
| JWT signing error on sign-in | Secret length in `.env` is shorter than the required key bit length | Regenerate the signing key in `.env` to match `.env.example` and restart the backend service. |
| File upload or preview fails | Object storage container is unhealthy or bucket has not been initialized | Confirm that the MinIO service is healthy and the `inspection-evidence` bucket is present. |
| Mobile app cannot connect | Emulator or phone points at `localhost` instead of the host machine | Set `API_BASE_URL` to `http://10.0.2.2:8080/api/v1` on Android emulators or your host LAN IP on physical phones. |
| AI Vision returns no detections | Vision service or external fallback key is unreachable | Confirm that the `ai-inference` container is running cleanly before triggering batch detection again. |

## 3. User Manual

The screenshots in this manual use sample accounts and building records across live web and mobile workflows.

### 3.1 Overview

SmartDroneInspection separates operational duties across four canonical roles. Each role signs in to its own dedicated web portal, while the mobile application serves Customers exclusively.

| Actor | Platform | Primary Responsibilities |
| --- | --- | --- |
| **Administrator (`ADMIN`)** | Web Portal (Administrator) | Manages platform accounts, global commission and deposit rates, operational lead times, AI auto-confirm thresholds, asset categories, drone document catalogs, pilot licence classes, rating criteria, and audit logs. |
| **Manager (`MANAGER`)** | Web Portal (Manager) | Reviews Partner Inspector applications and drone registrations, claims service requests, prepares VND quotations, uploads signed contracts, dispatches eligible crews, audits field records, approves and publishes reports, verifies Customer settlements, disburses Inspector payouts, and handles refunds. |
| **Inspector (`INSPECTOR`)** | Web Portal (Operations) | Registers and maintains owned drones, accepts or declines assigned missions, contacts Managers via **Need help?** when schedule or permit blockers arise, submits flight permits, executes field sessions, uploads evidence, reviews AI defect detections, and submits technical reports. |
| **Customer (`CUSTOMER`)** | Web Portal (Customer) and Mobile App (Android) | Registers buildings with airspace screening, creates one-time, recurring, or post-remediation re-inspection requests, accepts quotations, tracks progress, reviews and accepts published reports, pays service fees via Sepay VietQR or VNPay, downloads notices and receipts, and rates Inspectors. |

Follow the four operational flows from onboarding to settlement. Administrators can go to Section 3.6 for platform settings and audit tasks. The red numbers in each figure match the numbered actions in its step.

| Flow | Domain Scope & Actors | Finish Condition |
| --- | --- | --- |
| **Flow 1: Building Asset and Inspector Drone Onboarding** | **MF1** · Customer, Inspector applicant, Inspector, Manager | The Customer can request an inspection for an **Active** building. An approved Inspector can view an approved drone in **Active Fleet**. |
| **Flow 2: Service Request, Quotation, Signed Contract and Crew Dispatch** | **MF2** · Customer (Web & Mobile), Manager | Quotation is accepted, signed agreement and upfront deposit are recorded, and an eligible Inspector and drone pair is assigned to the scheduled inspection. |
| **Flow 3: Mission Acceptance, Flight Permit, Field Work and AI Findings** | **MF3** · Inspector, Manager | Mission is accepted, flight permit and field checklists are completed and audited, captures are uploaded, AI findings are verified, and findings baseline is confirmed. |
| **Flow 4: Report Publication, Customer Settlement, Payout, Refunds and Re-Inspection** | **MF4** · Inspector, Manager, Customer | The Manager publishes the report, the Customer accepts it and pays the balance, and the Manager settles the Inspector payout when eligible. Follow the relevant steps for refunds, re-inspection, or ratings. |

### 3.2 Flow 1: Building Asset and Inspector Drone Onboarding

Customers register a building. On the partner side, the applicant completes Inspector onboarding and the approved Inspector registers an owned drone for Manager review. These tasks prepare both sides for dispatch.

#### Web Portal: Customer registration, building asset and notifications

**Step 1 — Create your Customer account.**

From the public home page, select **Sign up**.

❶ Enter your name and email, set and confirm your password, and accept the terms.

❷ Select **Create account** to request the email code.

Enter the six-digit code, then sign in when the portal returns you to the login page.

![Customer registration form](assets/manual/wf1-02-customer-register.png)

*Figure 6.1 — Customer registration form.*

**Step 2 — Add the building and run airspace screening.**

In **Assets**, select **New asset** and enter the name and category. Pin the building with **Pick on Google Maps**.

❶ Check the airspace result for the pin.

❷ Select **Xác nhận vị trí này** (Confirm this location), then save the building.

If the app blocks confirmation for a no-fly zone, review the pin. The **Restricted airspace** result allows you to save the location. Verify applicable flight permissions separately before field work.

![Building location and airspace result](assets/manual/wf1-03-airspace-map.png)

*Figure 6.2 — Building location and airspace result.*

**Step 3 — Verify the saved Active building.**

In **Assets**, select **Detail** on the building you added.

❶ Check that it is **Active** and the pinned location is correct.

![Saved Customer building details](assets/manual/wf1-06-customer-asset-detail.png)

*Figure 6.3 — Saved Customer building details.*

**Step 4 — Open linked updates from Notifications.**

❶ In the Customer portal, open **Notifications**.

❷ Select the alert for the request or inspection you want to follow.

![Customer notification linking to a work item](assets/manual/wf1-07-notifications-settings.png)

*Figure 6.4 — Customer notification linking to a work item.*

#### Customer Mobile App: Sign in, browse buildings and manage preferences

**Step 5 — Sign in on the Customer Mobile app.**

Open the SmartDroneInspection Android application using the Customer account created above.

❶ Enter your Customer email and password, then review the sign-in fields.

❷ Select **Sign in** to open the Customer home screen, or use **Forgot password?** if needed.

![Sign in on mobile](assets/manual/mob-login.png)

*Figure 6.5 — Customer sign-in on the mobile app.*

**Step 6 — Review KPI cards on the Mobile home dashboard.**

❶ Review the KPI cards on the home dashboard to see active assets, in-progress work, and settled fees.

❷ Open a record under **Recent inspections & fees** or tap **Payment & Finance History** above it to audit receipts.

![Find work that needs attention on mobile](assets/manual/mob-home.png)

*Figure 6.6 — Customer mobile home dashboard and work queue.*

**Step 7 — Open and filter the building list on Mobile.**

❶ Use the search box and status chips (**All**, **Active**, **Pending review**, **Inactive**) to filter buildings.

❷ Select a building card from the list (or tap **+ Register asset** in the bottom-right corner to add a new building).

![Open the building list on mobile](assets/manual/mob-assets.png)

*Figure 6.7 — Customer mobile building list and registration action.*

**Step 8 — Check building details and documents on Mobile.**

❶ Review the building summary and use **Edit asset** or **Retire asset** when changes are allowed.

❷ Inspect **Asset documents** or tap **Upload document** to manage attached files.

![Check a building record on mobile](assets/manual/mob-asset-detail.png)

*Figure 6.8 — Customer mobile building detail and document controls.*

**Step 9 — Review system alerts on Mobile.**

❶ Toggle **Unread only** to focus on unacknowledged system alerts.

❷ Tap a notification card to jump directly to the referenced request or inspection.

![Open a notification on mobile](assets/manual/mob-notifications.png)

*Figure 6.9 — Customer mobile notifications center.*

**Step 10 — Manage Language, Appearance, and Security settings on Mobile.**

❶ Update **Language** and **Appearance** preferences under **Preferences**.

❷ Use **Security** options to change your password, sign out all devices, or tap **Sign out**.

![Manage mobile account settings](assets/manual/mob-profile.png)

*Figure 6.10 — Customer mobile account preferences and security settings.*

#### Partner Inspector application and contract approval

**Step 11 — Apply as a Partner Inspector.**

Have your email address, clear photos of the front and back of your citizen ID card (CCCD), and a scan of your UAV pilot licence ready. On the Inspector sign-in page, select **Register as Inspector**.

❶ Enter your account details.

❷ Select **Tiếp tục** (Continue).

Upload both citizen ID photos, check the identity details, and enter the UAV licence number and class. Upload the licence scan, then enter the six-digit email code and submit the application.

![Partner Inspector application stages](assets/manual/wf2-01-inspector-apply.png)

*Figure 6.11 — Partner Inspector application stages.*

**Step 12 — Record the signed partner contract and approve the applicant.**

In the Manager portal, open **Inspector applications**, locate the applicant, and select **Review application**. Verify the licence details and scan.

❶ Select **Upload signed contract** to attach the signed partner agreement.

❷ Select **Approve** once the scan is attached.

![Signed partner contract upload in the Inspector application](assets/manual/wf2-inspector-contract.png)

*Figure 6.12 — Signed partner contract upload in the Inspector application.*

**Step 13 — Verify the approved partner in Partner inspectors.**

Open **Partner inspectors** in the Manager Governance section.

❶ Filter partner Inspectors by search text, **License class**, **License status**, or **Onboarding** status.

❷ Check flight experience and license validity in the roster table or open **Pilot profile**.

![Manager Partner inspectors directory](assets/manual/mgr-partner-inspectors.png)

*Figure 6.13 — Manager Partner inspectors directory and qualification filters.*

#### Inspector drone registration, fleet lifecycle and Manager approval

**Step 14 — Manage owned drones and open the Register New Drone form.**

Sign in as the approved Inspector and open **My drones** (open **Settings → Pilot Profile & Contract** at any time to check your active partner agreement or renew licence scans). Review the **Active Fleet** and **Submitted Applications** tabs to check MTOW tier and licence badges (`Class A` or `Requires Class B`), monitor registration expiry dates, or use **Update**, **Retire**, **Set Active**, and **Resubmit Application** on existing entries.

❶ Select **Register New Drone**.

![Opening the Register New Drone form](assets/manual/wf2-04-my-drones.png)

*Figure 6.14 — Opening the Register New Drone form from My Drones.*

**Step 15 — Submit the aircraft specs, photos and supporting documents.**

At the top of **Drone Registration Application**, you can select **Scan Photo / PDF** to extract aircraft specs from official certificates before filling any remaining fields.

❶ Enter the aircraft details, select its capabilities and attach the requested photos and documents. Attach at least one photo, the drone registration certificate, and proof of ownership. Include any other documents marked **Required** on the form.

❷ Select **Submit Application** and check that the application moves to **Submitted Applications** awaiting review.

![Drone registration form and submit action](assets/manual/wf2-05-drone-register-form.png)

*Figure 6.15 — Drone registration form and submit action.*

**Step 16 — Review, approve or reject the drone application as Manager.**

Open **Drone registrations** as Manager. Select **Review application** on a pending entry to verify uploaded drone photos, mandatory supporting files, and MTOW category compatibility against the Inspector pilot licence class, then enter a note and choose **Approve** (adding the aircraft to **Active Fleet**) or **Reject** with a required reason so the Inspector can revise and click **Resubmit Application**.

❶ Open **Drone registrations** as Manager.

❷ Find the pending aircraft and open **Review application**.

After approval, the Inspector verifies the **ACTIVE** aircraft card under **Active Fleet** in **My drones**.

![Manager drone registration queue](assets/manual/wf2-02-review-queue.png)

*Figure 6.16 — Manager drone registration queue.*

### 3.3 Flow 2: Service Request, Quotation, Signed Contract and Crew Dispatch

Request an inspection for an **Active** building. Follow the Web instructions in Step 1 or the Mobile instructions in Steps 2 and 3. Continue with Step 4 after submitting one request. The Manager records the signed agreement, the Customer pays the deposit, and the Manager assigns an eligible Inspector and drone.

#### Customer submits a service request (Web and Mobile)

**Step 1 — Create a service request on Web.**

Start with an **Active** building from Flow 1 and open **Service requests → New service request**.

❶ Select the building and inspection frequency. Set the first date at least 20 days ahead and complete the recurring schedule fields if shown.

❷ Select **Submit service request** and confirm the new request appears in the list.

![Building, schedule and submit controls for a service request](assets/manual/wf3-02-cus-new-request.png)

*Figure 6.17 — Building, schedule and submit controls for a service request.*

**Step 2 — Review open and submitted requests on Mobile.**

❶ Use the search field and stage chips to filter commercial requests by status.

❷ Select a request card to check progress (or tap **+ New service request** at the bottom right to create a request).

![Review service requests on mobile](assets/manual/mob-requests.png)

*Figure 6.18 — Customer mobile service requests list.*

**Step 3 — Prepare and submit a new service request on Mobile.**

❶ Choose the active building, schedule type (**One-time** or **Recurring**), preferred date, hours, and scope.

❷ Tap **Confirm** to submit the request so the Manager can prepare a quotation.

![Prepare a new service request on mobile](assets/manual/mob-new-request.png)

*Figure 6.19 — Customer mobile service request submission form.*

#### Manager claims the request, negotiates scope and issues quotation

**Step 4 — Claim the new service request.**

Open **Service requests** in the Manager portal.

❶ Select **Claim request** on the new request.

![Claim action for an open service request](assets/manual/wf3-claim.png)

*Figure 6.20 — Claim action for an open service request.*

**Step 5 — Clarify the scope via Manager Order Chat if needed.**

❶ In **Messages**, select the **Customer** tab and open the request thread.

❷ Ask about the inspection scope or proposed schedule. The Customer replies in the same request thread from the **Manager** tab in **Messages**.

![Order Chat for a Customer request](assets/manual/wf3-04-mgr-messages.png)

*Figure 6.21 — Order Chat for a Customer request.*

**Step 6 — Follow up on scope questions and attachments in Customer Messages (Web).**

❶ Switch between **Manager** and **Inspector** tabs and choose the relevant conversation thread.

❷ Review past updates and send follow-up details or attachments in the message panel.

![Customer Messages panel with Manager and Inspector tabs](assets/manual/cus-messages.png)

*Figure 6.22 — Customer Messages workspace across Manager and Inspector threads.*

**Step 7 — Send a commercial message from Customer Mobile Order Chat.**

❶ Read recent messages in the **Order Chat** thread.

❷ Enter your question at the bottom composer and tap the send button.

![Send a request message on mobile](assets/manual/mob-request-chat.png)

*Figure 6.23 — Customer mobile Order Chat thread.*

**Step 8 — Configure checkpoints and issue the VND quotation.**

Open the claimed request. Enter the scope, dates, and price. The quote uses the platform rates in effect when the Manager issues it.

❶ Select **Configure checkpoints** if the inspection scope needs changes.

❷ Select **Save quote** to send it for Customer review.

![Manager quotation form and save action](assets/manual/wf3-prepare.png)

*Figure 6.24 — Manager quotation form and save action.*

#### Customer reviews and accepts the quotation (Mobile and Web)

**Step 9 — Review the quotation summary on Mobile.**

❶ Review the current **Quotation** window and per-inspection fee summary.

❷ Open **Order Chat** to ask commercial questions or confirm changes with the Manager.

![Review the quotation on mobile](assets/manual/mob-request-detail.png)

*Figure 6.25 — Customer mobile quotation review and Order Chat trigger.*

**Step 10 — Accept the current quotation on Web.**

Open **Review quote** on the same request. Check the scope, date, and price.

❶ Select **Accept quote** and confirm.

![Customer quotation acceptance](assets/manual/wf3-accept-quote.png)

*Figure 6.26 — Customer quotation acceptance.*

#### Manager records the signed contract, verifies deposit and dispatches the crew

**Step 11 — Record the signed contract and confirm the deposit summary.**

After both parties sign, open **Record contract** in the Manager request workspace.

❶ Confirm **Signed scan recorded** and **Download signed contract** once the executed agreement PDF is attached (on pending contracts, use **Choose signed contract scan** and **Upload signed scan** or **Replace signed scan**).

❷ As Manager, check the **Contract deposit** rate and amount below the signed contract panel.

As Customer, open **Sign contract** for the same request. In **Contract deposit**, choose the Sepay VietQR or VNPay deposit option and complete payment. Wait for payment confirmation before the Manager continues to **Assign team**.

![Manager uploads the signed agreement](assets/manual/wf3-contract.png)

*Figure 6.27 — Manager records the signed agreement and upfront contract deposit summary.*

**Step 12 — Filter eligible partner crews and assign the Inspector and drone.**

Open **Assign team** after the contract and upfront deposit are recorded. Review the planned flight window under **Scheduled flight & assignment** and match qualified airframes and pilots.

❶ Open **Filters** to narrow available pairs by qualification match, aircraft altitude ceiling, drone capabilities, or Inspector rating.

❷ Choose **Select** beside an eligible Inspector and drone pair, then confirm assignment for the scheduled occurrence. Check the assigned team and flight window before the Inspector responds in Flow 3.

![Selecting an eligible partner Inspector and drone](assets/manual/wf3-partners-match.png)

*Figure 6.28 — Filtered partner Inspector and drone selection showing eligible matches.*

#### Schedule and deposit verification (Customer and Manager)

**Step 13 — Verify the upfront deposit and open the scheduled inspection as Customer.**

❶ Open **Scheduled** in the same Customer request and review the crew assignment status.

In **Scheduled inspection**, check the **Assigned** status and the paid deposit badge.

❷ Select **Open inspection**.

![Scheduled request and verified contract deposit](assets/manual/wf3-07-cus-quote-review.png)

*Figure 6.29 — Scheduled request showing verified contract deposit status and scheduled occurrence.*

**Step 14 — Track scheduled and reassignment-required occurrences in Manager Inspections.**

Open **Inspections** in the Manager portal to monitor dispatch status across all active and settled orders.

❶ Use the search box, status dropdown, and sort control to filter inspection occurrences.

❷ Inspect the **STAGE** progress, **PLATFORM FEE**, and **ACTION** menu to open deliverables, handle declining crews flagged **Reassignment required**, or check settlement.

![Manager Inspections register showing stage and action controls](assets/manual/mgr-inspections.png)

*Figure 6.30 — Manager Inspections list tracking pending, scheduled, reassignment-required, and settled orders.*

### 3.4 Flow 3: Mission Acceptance, Flight Permit, Field Work and AI Findings

Use this flow (`MF3`) with the dispatched Inspector account from Flow 2. The Inspector accepts the assignment, coordinates site access, submits a valid flight permit (or escalates blockers via **Need help?**), completes pre-flight, flight, and post-flight checklists for Manager audit, uploads evidence, and confirms the AI-assisted findings baseline.

#### Inspector mission acceptance, calendar and site access

**Step 1 — Open and accept the assigned mission.**

Sign in with the assigned Inspector account. In **Inspections**, open the assigned building and date.

❶ Select **Accept mission** when a response is pending.

If you cannot take the assignment, select **Decline mission** and give a reason so the Manager can reassign from **Inspections**.

![Inspector accepts a pending assignment](assets/manual/wf4-accept-mission.png)

*Figure 6.31 — Inspector accepts a pending assignment.*

**Step 2 — Monitor upcoming missions on the Inspection Schedule calendar.**

Open **Inspection Schedule** from the Inspector portal sidebar to review scheduled flight windows.

❶ Switch between **Month**, **Week**, **Day**, and **Year** calendar views or select **+ Today** to return to the current date.

❷ Click any scheduled inspection block on the calendar grid to inspect flight windows or open the inspection workspace directly.

![Inspector Monthly schedule calendar](assets/manual/wf8-03-ins-schedule-calendar.png)

*Figure 6.32 — Inspector schedule calendar showing upcoming field missions.*

**Step 3 — Confirm site access if needed.**

Open **Messages** from the Inspector portal sidebar or the inspection workspace header.

❶ Select the **Customer** or **Manager** tab and choose the matching conversation thread.

❷ Confirm the linked building inspection in the context selector at the top right of the chat panel.

❸ Attach access pass instructions or type arrival coordinates in the message composer and select **Send**.

![Inspector message composer for the selected inspection](assets/manual/wf4-site-access.png)

*Figure 6.33 — Inspector Messages workspace for site access coordination.*

#### Flight Permit and escalation handling

**Step 4 — Upload and save the self-attested Flight Permit.**

Have the valid permit file ready and confirm that it matches the assigned aircraft serial and planned window. Open **Flight Permit** while the inspection is scheduled.

❶ Enter the **Permit number**, **Issuing authority**, and validity window (**Valid from** and **Valid to**).

❷ Select **Choose permit file** (PDF, PNG, JPG, or WEBP, up to 25 MB). To update an existing permit later, open **Replace permit** on the saved permit card and select **Choose replacement permit file**.

❸ Select **Save flight permit**. If the assigned drone changes or the flight is rescheduled outside the permit window, check the permit status and save a replacement before field work.

![Flight Permit form with metadata inputs, file upload, and save button](assets/manual/wf4-permit-form.png)

*Figure 6.34 — Flight Permit metadata, file upload, and save controls.*

**Step 5 — Verify saved Flight Permit details or escalate using Need help?**

Review the saved permit summary on the **Flight Permit** card before proceeding to pre-flight.

❶ Check the **Flight permit** details (**Permit Number**, **Issuing Authority**, **Permitted Drone Serial**, **Validity Window**, and **Uploaded File**), or use **View permit document** and **Replace permit** to inspect or update the file.

❷ If a valid permit cannot be obtained for the scheduled window or the assignment needs reassignment, select **Need help?** in the workspace header, choose an urgency level and reason, and send the message to open **Partner Chat** with the assigned Manager.

![Inspection workspace Flight Permit panel and Need help button](assets/manual/ins-ws-permit.png)

*Figure 6.35 — Flight Permit summary panel and Need help escalation action.*

#### Field session checklists, telemetry execution and Manager audit

**Step 6 — Complete pre-flight checks.**

❶ Select **Pre-flight Check** in the progress bar.

❷ Verify and tick each item under **Required checks**, along with any applicable optional items below.

*Note:* Use **Check all** only after verifying every item it will mark.

![Required pre-flight checks and checklist controls](assets/manual/wf4-05-ins-preflight.png)

*Figure 6.36 — Required pre-flight checks and checklist controls.*

**Step 7 — Start the field session.**

Record any site observations under **Pre-flight note**.

❶ Select **Start session & Continue to Flight** after completing the checks.

![Start action at the end of pre-flight checks](assets/manual/wf4-start-session.png)

*Figure 6.37 — Start action at the end of pre-flight checks.*

**Step 8 — Record flight telemetry or import a flight log and finish sorties.**

In **Flight Operation**, record telemetry with **SmartDroneHub** if connected. With telemetry active, select **Complete flight** after each sortie. Continue to **Post-flight & Items** after the final sortie.

❶ Use **Choose log** if you need to import a supported flight log. The control is shown here after session closure.

![Flight log import after the session closes](assets/manual/wf4-06-ins-flightsession.png)

*Figure 6.38 — Flight log import after the session closes.*

**Step 9 — Complete post-flight checks and close the field session.**

❶ Verify that **Post-flight & Items** is the active workspace step.

❷ Complete the **Post-flight completion checklist** and mark the **Target Building Inspection Items** you verified.

Select **Complete session & Continue to Evidence** (or **Save changes & Continue to Evidence** if updating checklists on a completed field session). Supply a reason if the app prompts for an explanation of remaining items. If field work cannot continue, use **Abort session** and record why.

![Post-flight stage and building inspection items](assets/manual/wf4-07-ins-postflight.png)

*Figure 6.39 — Post-flight stage and building inspection items.*

**Step 10 — Audit the permit and flight record as Manager.**

❶ Open **Field & Evidence Audit** in the Manager inspection workspace.

Check the permit details under **Flight Permit**.

❷ Select **Show flight report** to review the recorded flight.

![Manager audit of the permit and flight record](assets/manual/wf4-08-mgr-audit.png)

*Figure 6.40 — Manager audit of the permit and flight record.*

#### Field evidence upload, AI defect detection and findings confirmation

**Step 11 — Upload inspection photo and video captures.**

After completing the field session, open **Field Evidence** with the inspection captures ready.

❶ In **Field Evidence**, select **Choose files** and then **Upload**. Photos may be up to 10 MB and MP4 videos up to 2 GB.

❷ Verify that the files appear in the evidence register. Wait for video processing before checking playback.

![Evidence upload and registered captures](assets/manual/wf5-01-ins-evidence.png)

*Figure 6.41 — Evidence upload and registered captures.*

**Step 12 — Run batch AI defect detection on uploaded images.**

❶ In **Defect Findings**, select **Analyze all images** to run detection on eligible photos.

*Optional:* When findings are present, select **Draft all notes** if you want suggested technical notes for them. Review the evidence yourself before accepting a detection or an AI-drafted note.

![Batch detection and note drafting controls](assets/manual/wf5-02-ins-findings-toolbar.png)

*Figure 6.42 — Batch detection and note drafting controls.*

**Step 13 — Compare detected regions and decide each suggested finding.**

❶ Turn on **Show detected regions** to compare the marked region with the evidence photo.

❷ Choose a decision for the finding: select **Confirm** when supported by the evidence, **Edit / Change defect** to adjust the label or severity, or **Remove** if the suggestion is not supported.

*Optional:* Use **Draft note with AI** before confirming when you want a suggested technical note, and review the text before saving.

![Evidence, suggested note and finding decision](assets/manual/wf5-03-ins-findings-card.png)

*Figure 6.43 — Evidence, suggested note and finding decision.*

**Step 14 — Confirm the findings baseline and proceed to report.**

❶ Review confirmed findings marked **Included in report** under **Inspector findings** (use **Edit** or **Remove** if adjustments are needed while unsubmitted). Resolve or remove any **Unconfirmed** suggestions before continuing.

❷ Once field work is complete and evidence is available, select **Continue to Report** to confirm the findings and open **Review & Submit**. If there are no findings, review the confirmation and select **Confirm and continue**.

![Confirmed findings baseline and navigation to Review & Submit](assets/manual/wf5-04-ins-findings-confirm.png)

*Figure 6.44 — Confirmed findings baseline and navigation to Review & Submit.*

### 3.5 Flow 4: Report Publication, Customer Settlement, Payout, Refunds and Re-Inspection

Start when the Inspector has confirmed the findings in Flow 3. The Inspector submits the report for Manager review. After publication, the Customer reviews and accepts the report and pays the balance. The Manager verifies Customer settlement before paying the Inspector. Use the refund, re-inspection, and rating steps when they apply.

#### Inspector submits report and Manager publishes deliverable

**Step 1 — Review the report summary and submit for review.**

In **Review & Submit**, check the findings and flight operations previews, and verify the AI executive summary against the uploaded evidence.

❶ Select **Submit for review**, then **Confirm and Submit**. Verify that the report is **Submitted**.

If the Manager returns the deliverable with feedback, address the return reason, revise the report, and submit again.

![Inspector submission action in the report preview](assets/manual/wf6-submit-report.png)

*Figure 6.45 — Inspector submission action in the report preview.*

**Step 2 — Review and publish the submitted report as Manager.**

Open the submitted report from **Inspections → Report Decision** (`Step 2` in **Inspection review**) and audit the deliverable against the evidence.

❶ Approve and publish the report directly to the Customer with **Approve report**, or return it with **Return with reason**.

![Manager report decision controls](assets/manual/wf6-decision.png)

*Figure 6.46 — Manager report decision controls.*

#### Customer reviews report, accepts deliverable and completes payment (Web and Mobile)

**Step 3 — Open the published report on Customer Web.**

In the Customer web portal, open **Inspections**.

❶ Use the search box, status filter dropdown, and sort controls to locate inspections ready for acceptance or payment.

❷ Select an inspection row marked **Published** and open its **Inspection Report** tab to review the deliverable.

![Customer inspections list with published reports](assets/manual/wf6-04-cus-inspections.png)

*Figure 6.47 — Customer inspections list with published reports.*

**Step 4 — Find the scheduled or published inspection on Mobile.**

❶ Use the search bar and stage filters (**All**, **In progress**, **Report ready**) to locate an occurrence.

❷ Select the matching inspection card to view field progress or its published report.

![Find the scheduled inspection on mobile](assets/manual/mob-inspections.png)

*Figure 6.48 — Customer mobile inspections list.*

**Step 5 — Follow inspection milestones, field sessions, and evidence on Mobile.**

❶ Check **Inspection lifecycle** milestones from dispatch through Manager review and publication.

❷ Review **Field sessions** notes once completed (and scroll to **Captured evidence** below).

![Follow inspection progress on mobile](assets/manual/mob-inspection-detail.png)

*Figure 6.49 — Customer mobile inspection detail milestones and evidence.*

**Step 6 — Read the AI Executive Summary and download official PDF report on Mobile.**

❶ Check the published report version and tap **Download official PDF** for the signed deliverable.

❷ Review the **AI Executive Summary** before accepting the report or requesting clarification.

![Open the published report on mobile](assets/manual/mob-inspection-report.png)

*Figure 6.50 — Customer mobile published report preview and PDF download.*

**Step 7 — Accept the published report on Customer Web.**

❶ Select **File a dispute / Request clarification** if a published finding needs revision before acceptance.

❷ Otherwise select **Accept Report**, then **Confirm & Accept Report** to unlock payment.

![Customer accepts the published report](assets/manual/wf6-accept-report.png)

*Figure 6.51 — Customer accepts the published report.*

**Step 8 — Pay the remaining service fee via Sepay VietQR or VNPay.**

Open **Service Payment** after accepting the report. Check **Amount to pay**, which is the agreed contract total less the confirmed deposit. Select **Download payment notice (PDF)** if you need a copy before paying.

❶ Choose **Pay with VietQR (Sepay)** or **Pay with VNPay** and follow the gateway instructions.

![Payment options after report acceptance](assets/manual/wf6-pay-options.png)

*Figure 6.52 — Payment options after report acceptance.*

**Step 9 — Verify payment confirmation and download the receipt on Web.**

❶ Check **Payment confirmed** and verify the recorded gateway method and order reference.

❷ Select **Download payment receipt (PDF)** if you need a copy.

![Confirmed Customer payment and receipt download](assets/manual/wf6-05-cus-report-pay.png)

*Figure 6.53 — Confirmed Customer payment and receipt download.*

**Step 10 — Audit Customer payment and deposit records in Payment history.**

Open **Payment history** in the Customer web portal to review deposits and final settlements.

❶ Review the **Contract deposits (upfront)** register for deposit method, confirmed timestamp, and gateway reference (scroll down for **Flight settlements**).

❷ Use **View receipt**, **Download**, or **Open contract** on any row to retrieve official payment proof or jump back to the signed agreement.

![Customer payment history and deposit receipt actions](assets/manual/wf6-06-cus-finance.png)

*Figure 6.54 — Customer payment history and deposit receipt actions.*

**Step 11 — Check invoice settlement status and receipts on Mobile.**

❶ Review the **Service invoice** breakdown (`Contract total`, `Deposit paid (30%)`, **Total paid**) and tap **Receipt PDF** once paid.

❷ Confirm **Payment confirmed!** status, then tap **Download official PDF** or **Request Re-inspection** when needed (and rate the Inspector below when active).

![Open payment and receipt actions on mobile](assets/manual/mob-inspection-settlement.png)

*Figure 6.55 — Customer mobile settlement status and receipt download.*

**Step 12 — Download deposit and settlement receipts in Mobile Payment & Finance History.**

❶ Review a **Contract deposits** card showing the upfront 30% **Sepay (VietQR)** payment reference and confirmed timestamp.

❷ Tap **Download deposit receipt** or **Open contract** directly (scroll down for **Flight settlements**).

![Customer mobile Payment & Finance History](assets/manual/mob-finance-history.png)

*Figure 6.56 — Customer mobile Payment & Finance History and deposit receipt actions.*

#### Manager settlement reconciliation, Inspector payout and three-bucket refunds

**Step 13 — Verify Customer Settlement against the inspection invoice.**

After Customer payment completes, open **Customer Settlement** (`Step 3` in **Inspection review**).

❶ Open **Customer Settlement** in the Manager inspection workspace.

Compare the recorded acceptance and **Customer paid** summary with the **Service invoice**.

❷ Select **Download receipt (PDF)** when you need the receipt for reconciliation.

![Manager view of Customer settlement and invoice details](assets/manual/wf6-07-mgr-settlement.png)

*Figure 6.57 — Manager view of Customer settlement and invoice details.*

**Step 14 — Reconcile deposits, remaining settlements, and commission in Revenue & payments.**

Open **Revenue & payments** in the Manager portal.

❶ Use the **Type** filter across `All types`, `Contract deposits (30%)`, and `Remaining settlements`, alongside status or method dropdowns, to isolate specific cash inflows.

❷ Inspect **Collected** cash, **Platform commission**, and row action icons to view receipts or open linked transaction details.

![Manager revenue ledger and per-inspection transactions](assets/manual/wf6-08-mgr-finance-history.png)

*Figure 6.58 — Manager revenue ledger with Type filter and transaction breakdown.*

**Step 15 — Disburse the Inspector payout via SePay VietQR.**

After **Customer Settlement** shows **Customer paid**, select **Continue to Inspector Payout** to open Step 4 in **Inspection review**. Open **Inspector payouts** in the sidebar at any time to filter payout batches or click **Details** to verify transfer status.

Check the contract value and commission in **Payout breakdown**, then verify the **Recipient bank account** details.

❶ Confirm the **Inspector net payout** amount.

❷ Select **Pay Inspector via SePay (VietQR)** when ready to disburse the partner Inspector net share.

![Manager Inspector payout breakdown and VietQR disbursement button](assets/manual/wf6-payout.png)

*Figure 6.59 — Manager Inspector payout breakdown and VietQR disbursement control.*

**Step 16 — Verify the settled Inspector payout reference.**

After disbursement completes, confirm the settled payout record on **Inspector Payout** (`Step 4`).

❶ Confirm step progress shows **Inspector Payout** completed.

❷ Check the recorded reference in the **Inspector payout settled** banner. Match the bank details and the **Inspector net payout** to your transfer record.

![Manager workspace Inspector Payout breakdown and bank transfer confirmation](assets/manual/wf7-03-mgr-payout-ws.png)

*Figure 6.60 — Workspace Inspector Payout breakdown and bank transfer reference.*

**Step 17 — Process a refund when a refund is due.**

When a settled or deposit-backed mission must be cancelled or refunded from **Customer Settlement**, select **Refunds & adjustments** to open the refund workflow.

❶ Review the **Customer paid** amount, payment method, and **Total paid** summary banner at the top of the modal.

❷ Enter **Refund amount (per contract)**, select **Reason code** and **Service stage**, enter any applicable **Inspector receivable plan** and **Platform absorbed plan** allocations, and select **Initiate refund**.

Initiation places a hold on the Inspector payout. Transfer the refund externally, then return to **Refunds & adjustments**. Enter the **External transfer reference** and the accounting allocation, attach the transfer evidence, and select **Record completed transfer**.

![Manager three-bucket refund allocation modal](assets/manual/wf7-02-mgr-refund-3bucket.png)

*Figure 6.61 — Three-bucket cancellation refund and receivable allocation modal.*

#### Optional Customer tasks after settlement

**Step 18 — Schedule a post-remediation re-inspection after Customer settlement.**

After completing site repairs, open **Service Payment** on a settled inspection with confirmed defects and select **Schedule Re-inspection** in the **Post-Remediation Re-inspection** card. Web and Mobile interfaces warn when a **Resolved** verdict expires within 14 days so another follow-up can be scheduled cleanly if needed.

❶ Verify that the dialog links to the source inspection record cleanly.

❷ Select one-time or recurring cadence, pick an **Inspection date** honoring the platform minimum lead-time rule (20 days by default), and select **Submit service request**.

![Customer post-remediation re-inspection request modal](assets/manual/wf8-01-schedule-reinspection.png)

*Figure 6.62 — Post-remediation re-inspection request linked to a settled inspection.*

**Step 19 — Rate Inspector performance across platform criteria.**

On the same settled inspection workspace, select **Rate Inspector** (or **Edit rating** within the 7-day edit window) to submit a Customer quality evaluation.

❶ Rate **Overall** satisfaction together with active platform criteria such as **Communication**, **Professionalism**, and **Evidence & report**.

❷ Enter optional written feedback and select **Submit rating** (Managers rate timeliness, technical accuracy, and SOP safety separately).

![Customer Inspector rating modal with dynamic criteria](assets/manual/wf8-02-rate-inspector.png)

*Figure 6.63 — Customer Inspector rating dialog displaying Admin-configured criteria.*

### 3.6 Platform Administration

Sign in as an Administrator and go to the task you need. Settings in this section apply across the platform.

#### Platform telemetry dashboard and user account management

**Step 1 — Monitor platform metrics and live service status telemetry.**

Open **Dashboard** in the Administrator portal to verify platform KPIs and service health.

❶ Track **Active users**, **Pending MF1 reviews**, **AI detections this month**, and cumulative **Platform volume**.

❷ Check live service status indicators for backend services, AI Vision inference, object storage, and flight telemetry readiness to check which services are available.

![Admin Platform overview KPIs and Service Status telemetry](assets/manual/wf9-01-adm-dashboard.png)

*Figure 6.64 — Administrator Dashboard showing platform KPIs and Service Status cards.*

**Step 2 — Provision and manage user accounts across platform roles.**

Open **Platform accounts** in the Governance section.

❶ Select **+ New account** to provision new internal operator accounts (**ADMIN** or **MANAGER**) or customer accounts.

❷ Search by name or email, filter by role or account status, and select **Manage** on any directory row to inspect details or adjust account access.

![Admin Platform accounts directory and provisioning controls](assets/manual/wf9-06-adm-platform-accounts.png)

*Figure 6.65 — Platform accounts directory showing role filters and provisioning controls.*

#### Global financial rates and AI threshold settings

**Step 3 — Configure contract deposit rate and platform commission.**

Open **Platform settings → Finance & Commission**.

❶ Review or adjust **Contract Deposit Rate (%)** and **Commission Rate (%)**.

❷ Verify the live **Sample Settlement Breakdown** preview for a reference order, then select **Save Rates** to apply changes prospectively to newly issued quotations.

![Admin Finance & Commission policy settings](assets/manual/wf9-02-adm-finance-settings.png)

*Figure 6.66 — Finance & Commission tab with deposit rate, commission rate, and live settlement breakdown.*

**Step 4 — Tune AI auto-confirm threshold and inspect model confidence metrics.**

Open **Platform settings → AI & Model Performance** (after reviewing **Operations & Dispatch** and **Inspector Ratings** tabs as needed).

❶ Enable **AI Auto-Confirm Threshold**, move the slider (`50%` to `100%`, default `70%`), and select **Save threshold**.

❷ Review **AI Model Performance & Confidence** acceptance rates across confidence bands and defect classes to decide whether auto-confirm sensitivity should be raised or lowered.

![Admin AI & Model Performance threshold and telemetry dashboard](assets/manual/wf9-04-adm-ai-settings.png)

*Figure 6.67 — AI & Model Performance threshold configuration and detection breakdown.*

#### Aviation document, licence class and asset catalogs

**Step 5 — Maintain the aircraft documentation catalog.**

Use this catalog to set which supporting documents Inspectors must provide when registering drones.

❶ Open the **Drone Documents** tab under **Drone & Flight config** (use **+ Add Document** to define new types).

❷ Review each document code, **REQUIREMENT** (`Required` or `Optional`), and **STATUS** (`Active` or `Inactive`).

![Aircraft documentation catalog](assets/manual/adm-flight-config-documents.png)

*Figure 6.68 — Administrator Drone Documents catalog defining required and optional onboarding files.*

**Step 6 — Inspect and maintain configured UAV pilot licence classes.**

❶ Open the **UAV License Classes** tab (use **+ Add license class** to configure a new class).

❷ Check class names, regulatory descriptions, and active status used by onboarding and dispatch checks.

![Configured UAV licence classes](assets/manual/adm-license-classes.png)

*Figure 6.69 — Administrator UAV License Classes table governing pilot qualifications.*

**Step 7 — Manage authorized asset categories and default checkpoints.**

Open **Asset catalog** in the Administrator portal.

❶ Filter asset categories by search text, checkpoint status, or sort order.

❷ Review category codes and default checkpoint counts, or click **Manage** to inspect category rules.

![Authorized asset categories catalog](assets/manual/adm-asset-catalog.png)

*Figure 6.70 — Administrator asset catalog with default inspection checkpoint counts.*

#### System audit verification

**Step 8 — Review administrative and operational Audit Logs.**

Open **Audit logs** in the Administrator portal to verify account provisioning, policy changes, and partner approvals.

❶ Filter logs by actor or target query, **Action**, **Outcome**, or **Time range**.

❷ Scan the chronological audit table to verify who performed an action and whether it succeeded.

![Administrator audit logs table](assets/manual/adm-audit-logs.png)

*Figure 6.71 — Administrator audit logs showing actor filters and chronological event history.*
