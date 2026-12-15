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
| 3 | Source Codes | The four repositories contain the Spring Boot backend, React web portal, Flutter Customer app and project documentation. Section 2 lists setup instructions. |
| 4 | Database Script(s) | Forward-only Flyway migration scripts building the PostgreSQL 17 release schema. See Report 4, Section 2 for the database architecture and physical schema. |
| 5 | Final Report Document | Capstone Reports 1 to 7 exported against the official university templates. |
| 6 | Test Cases Document | `Report5_Test Report.xlsx` (24 feature sheets covering 154 cases) and `Report5_Unit Test.xlsx` (14 functional unit-test sheets). |
| 7 | Defects List | The Defects sheet in Project Tracking records the affected feature, owner, status and resolution. |
| 8 | Issues List | The Issues sheet in Project Tracking records each issue, its impact and follow-up action. |
| 9 | Slide | Final defence presentation deck covering architecture, live demonstration flows, and verification metrics. |

## 2. Installation Guides

Follow the hardware, software, and component setup instructions below to clone, configure, and run the complete SmartDroneInspection stack locally.

### 2.1 System Requirements

#### 2.1.1 Hardware Requirements

##### 2.1.1.1 Web Application

The development machine hosts the browser, local services and database.

| Resource | Minimum | Recommended |
| --- | --- | --- |
| Processor (CPU) | 64-bit x86 processor, 4 logical cores | 64-bit x86 or Apple Silicon processor, 8+ logical cores |
| Memory (RAM) | 8 GB RAM | 16 GB RAM (for concurrent Docker, YOLO11 inference, and Android emulator) |
| Disk Space | 40 GB free SSD storage | 60 GB+ free SSD storage |
| Network | Local loopback plus outbound HTTPS for npm, Maven, and payment sandboxes | Broadband connection; UDP port `14551` and TCP port `5762` open locally if testing MAVLink telemetry |

##### 2.1.1.2 Mobile Application

The Customer app runs on a physical Android device or an emulator.

| Resource | Physical device | Android emulator |
| --- | --- | --- |
| Device | Android phone with USB debugging for local development | Android virtual device on the development machine |
| Connection | Wi-Fi with access to the backend host | Virtual network with access to the host |
| Storage | Free space for the app and downloaded reports | Host disk space for the Android system image and app data |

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

Install Docker Desktop using the instructions for your operating system at https://docs.docker.com/get-docker/.

![Docker Desktop installation options](assets/setup/docker.png)

*Figure 6.1 — Docker Desktop installation options.*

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

#### 2.2.3 Front-end

##### 2.2.3.1 Web Portal (React & Vite)

Install Node.js using the instructions for your operating system at https://nodejs.org/en/download.

![Node.js installation options](assets/setup/nodejs-org.png)

*Figure 6.2 — Node.js installation options.*

1. Open a terminal in `SmartDroneInspection-Frontend`.
2. Install packages and launch the development server:

```bash
npm ci
npm run dev
```

3. Open `http://localhost:3000` in Chrome or Edge and confirm that the public landing and sign-in pages load. Vite proxies `/api` requests to `http://localhost:8080` by default.

##### 2.2.3.2 Customer Mobile App (Flutter)

Install Flutter using the instructions for your operating system at https://docs.flutter.dev/install.

![Flutter installation options](assets/setup/docs-flutter.png)

*Figure 6.3 — Flutter installation options.*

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

#### 2.2.4 First Sign-In Verification and Troubleshooting

Sign in to http://localhost:3000 using the `AUTH_BOOTSTRAP_EMAIL` and `AUTH_BOOTSTRAP_PASSWORD` credentials configured in `.env`. Change the initial password immediately and confirm that **Platform accounts** opens.

| Symptom | Likely Cause | Recommended Resolution |
| --- | --- | --- |
| Backend fails to start | Failing dependency health check or missing environment variable | Run `docker compose logs backend` to verify database connectivity, mail configuration, and required secrets. |
| JWT signing error on sign-in | Secret length in `.env` is shorter than the required key bit length | Regenerate the signing key in `.env` to match `.env.example` and restart the backend service. |
| File upload or preview fails | Object storage container is unhealthy or bucket has not been initialized | Confirm that the MinIO service is healthy and the `inspection-evidence` bucket is present. |
| Mobile app cannot connect | Emulator or phone points at `localhost` instead of the host machine | Set `API_BASE_URL` to `http://10.0.2.2:8080/api/v1` on Android emulators or your host LAN IP on physical phones. |
| AI Vision returns no detections | Vision service or external fallback key is unreachable | Confirm that the `ai-inference` container is running cleanly before triggering batch detection again. |

## 3. User Manual

The screenshots use example accounts and asset records from the web portal.

### 3.1 Overview

Sign in to the web portal for your role.

| Actor | Platform | Primary Responsibilities |
| --- | --- | --- |
| **Administrator (`ADMIN`)** | Web Portal (Administrator) | Manages platform accounts, global commission and deposit rates, operational lead times, AI auto-confirm thresholds, asset categories, drone document catalogs, pilot licence classes, rating criteria, and audit logs. |
| **Manager (`MANAGER`)** | Web Portal (Manager) | Reviews Partner Inspector applications and drone registrations, claims service requests, prepares VND quotations, uploads signed contracts, dispatches eligible crews, audits field records, approves and publishes reports, verifies Customer settlements, disburses Inspector payouts, and handles refunds. |
| **Inspector (`INSPECTOR`)** | Web Portal (Operations) | Registers and maintains owned drones, accepts or declines assigned missions, contacts Managers via **Need help?** when schedule or permit blockers arise, submits flight permits, executes field sessions, uploads evidence, reviews AI defect detections, and submits technical reports. |
| **Customer (`CUSTOMER`)** | Web Portal and mobile app (Customer) | Registers buildings with airspace screening, creates one-time, recurring, or post-remediation re-inspection requests, accepts quotations, tracks progress, reviews and accepts published reports, pays service fees via Sepay VietQR or VNPay, downloads notices and receipts, and rates Inspectors. |

Follow the four operational flows from onboarding to settlement. Administrators can go to Section 3.6 for platform settings and audit tasks. Customer mobile instructions are in Section 3.7.

| Workflow | Domain Scope & Actors | Finish Condition |
| --- | --- | --- |
| **Workflow 1: Building Asset and Inspector Drone Onboarding** | **MF1** · Customer, Inspector applicant, Inspector, Manager | The Customer can request an inspection for an **Active** building. An approved Inspector can view an approved drone in **Active Fleet**. |
| **Workflow 2: Service Request, Quotation, Signed Contract and Crew Dispatch** | **MF2** · Customer, Manager | Quotation is accepted, signed agreement and upfront deposit are recorded, and an eligible Inspector and drone pair is assigned to the scheduled inspection. |
| **Workflow 3: Mission Acceptance, Flight Permit, Field Work and AI Findings** | **MF3** · Inspector, Manager | Mission is accepted, flight permit and field checklists are completed and audited, captures are uploaded, AI findings are verified, and findings baseline is confirmed. |
| **Workflow 4: Report Publication, Customer Settlement, Payout, Refunds and Re-Inspection** | **MF4** · Inspector, Manager, Customer | The Manager publishes the report, the Customer accepts it and pays the balance, and the Manager settles the Inspector payout when eligible. Follow the relevant steps for refunds, re-inspection, or ratings. |

### 3.2 Workflow 1: Building Asset and Inspector Drone Onboarding

Customers register a building. On the partner side, the applicant completes Inspector onboarding and the approved Inspector registers an owned drone for Manager review. These tasks prepare both sides for dispatch.

#### 3.2.1 Web Portal: Customer registration, building asset and notifications

**Step 1 — Create your Customer account.**

From the public home page, select **Sign up**.

1. Enter your name and email, set and confirm your password, and accept the terms.

2. Select **Create account** to request the email code.

Enter the six-digit code, then sign in when the portal returns you to the login page.

![Customer registration form](assets/manual/wf1-02-customer-register.png)

*Figure 6.4 — Customer registration form.*

**Step 2 — Fill in the new asset form.**

In **Assets**, select **New asset**.

1. Keep or change the suggested **Asset code**, enter **Asset name**, and select an active **Category**.

2. Select **Pick on Google Maps** to set **Location**. Use **Use my GPS** only when you are at the site and the browser has location permission.

Enter a **Description**, **Structure height (m)** and **Footprint area (m²)** if available. Select **Choose images** to add optional asset photos.

![Required asset fields and the map picker action](assets/manual/wf1-new-asset.png)

*Figure 6.5 — Required asset fields and the map picker action.*

**Step 3 — Confirm the location and create the asset.**

1. Check the airspace result for the pin.

2. Select **Confirm this location**. Back in **New Asset**, check the location and select **Create Asset**. Confirm the asset appears in **Assets**.

If the app blocks confirmation for a no-fly zone (**Invalid (Inside no-fly zone)**), review the pin. Locations inside a restricted zone can still be confirmed and saved. Verify applicable flight permissions separately before field work.

![Building location and airspace result](assets/manual/wf1-03-airspace-map.png)

*Figure 6.6 — Building location and airspace result.*

**Step 4 — Verify the saved Active building.**

In **Assets**, select **Detail** on the building you added.

1. Check that it is **Active** and the pinned location is correct.

![Saved Customer building details](assets/manual/wf1-06-customer-asset-detail.png)

*Figure 6.7 — Saved Customer building details.*

**Step 5 — Open linked updates from Notifications.**

1. In the Customer portal, open **Notifications**.

2. Select the alert for the request or inspection you want to follow.

![Customer notification linking to a work item](assets/manual/wf1-07-notifications-settings.png)

*Figure 6.8 — Customer notification linking to a work item.*

#### 3.2.2 Partner Inspector application and contract approval

**Step 6 — Apply as a Partner Inspector.**

Have your email address, clear photos of the front and back of your citizen ID card (CCCD), and a scan of your UAV pilot licence ready. On the Inspector sign-in page, select **Register as Inspector**.

1. Enter your full name, email, password and password confirmation. Enter a phone number if you want to include one.

2. Select **Continue**.

On the identity and licence page, upload both citizen ID photos (**Front side** and **Back side**), verify the citizen ID or passport number, enter the UAV licence number and select the licence class. Upload the licence scan. Add the expiry date and residential address or operating area if available, then select **Continue**. On the verification page, enter the six-digit email code and select **Verify & submit for review**. Check for **Application Submitted**.

![Partner Inspector application stages](assets/manual/wf2-01-inspector-apply.png)

*Figure 6.9 — Partner Inspector application stages.*

**Step 7 — Record the signed partner contract and approve the applicant.**

In the Manager portal, open **Inspector applications**, locate the applicant, and select **Review application**. Verify the licence details and scan.

1. Select **Upload signed contract** to attach the signed partner agreement.

2. Confirm **Signed contract uploaded**, then choose **Approve**.

To decline a pending application, select **Reject**, enter the **Rejection reason**, and select **Confirm rejection**. Select **Cancel** to return to the review.

**Step 8 — Verify the approved partner in Partner inspectors.**

Open **Partner inspectors** in the Manager Governance section.

1. Filter partner Inspectors by search text, **License class**, **License status**, or **Onboarding** status.

2. Check flight experience and license validity in the roster table or open **Pilot profile**.

![Manager Partner inspectors directory and qualification filters](assets/manual/mgr-partner-inspectors.png)

*Figure 6.10 — Manager Partner inspectors directory and qualification filters.*

#### 3.2.3 Inspector drone registration, fleet lifecycle and Manager approval

**Step 9 — Manage owned drones and open the Register New Drone form.**

Sign in as the approved Inspector and open **My drones** (open **Settings → Pilot Profile & Contract** at any time to check your active partner agreement or renew licence scans). Review the **Active Fleet** and **Submitted Applications** tabs to check MTOW tier and licence badges (`Class A` or `Requires Class B`), monitor registration expiry dates, or use **Update**, **Retire**, **Set Active**, and **Resubmit Application** on existing entries.

1. Select **Register New Drone**.

![Opening the Register New Drone form from My Drones](assets/manual/wf2-04-my-drones.png)

*Figure 6.11 — Opening the Register New Drone form from My Drones.*

**Step 10 — Submit the aircraft specs, photos and supporting documents.**

At the top of **Drone Registration Application**, you can select **Upload PDF / DOCX / Image** to extract aircraft specs from official certificates before filling any remaining fields.

1. Enter **Drone Model**, **Manufacturer**, **Airframe Serial Number**, **UAV Registration Number**, and **Registration Expiry**. Enter the maximum takeoff weight and relevant flight and camera specifications, then select the capabilities the drone supports. Use **Upload Photos** to attach at least one image. Use **Choose document** for **Drone Registration**, **Proof of Ownership**, and any other document marked **Required**.

2. Select **Submit Application** and check that the application moves to **Submitted Applications** awaiting review.

![Drone registration form and submit action](assets/manual/wf2-05-drone-register-form.png)

*Figure 6.12 — Drone registration form and submit action.*

**Step 11 — Review, approve or reject the drone application as Manager.**

Open **Partner network** and choose **Drone registrations** as Manager. Select **Review application** on a pending entry to verify uploaded drone photos, mandatory supporting files, and MTOW category compatibility against the Inspector pilot licence class, then choose **Approve** to add the drone to **Active Fleet**. To reject, enter the reason in **Review note / Rejection reason** and select **Reject**. The Inspector opens **Submitted Applications**, selects **Resubmit Application** for the rejected entry, corrects the details or attachments and submits it again.

1. Open **Partner network** and choose **Drone registrations** as Manager.

2. Find the pending aircraft and open **Review application**.

After approval, the Inspector verifies the **Active** aircraft card under **Active Fleet** in **My drones**.

![Manager drone registration queue](assets/manual/wf2-02-review-queue.png)

*Figure 6.13 — Manager drone registration queue.*

### 3.3 Workflow 2: Service Request, Quotation, Signed Contract and Crew Dispatch

Request an inspection for an **Active** building. The Manager quotes the service and records the signed agreement. The Customer pays the deposit, and the Manager assigns an eligible Inspector and drone.

#### 3.3.1 Customer submits a service request

**Step 1 — Create a service request on Web.**

Start with an **Active** building from Workflow 1 and open **Service requests → New service request**.

1. Under **Asset / structure**, select the building. Choose the **Inspection frequency**. For a one-time request, select **Inspection date** on or after the earliest displayed date. For a recurring request, select **First expected inspection date**, choose **Repeat every** and the interval when shown, then choose how **Schedule ends**. Enter **Total planned inspections** or **Schedule end date**, as applicable.

2. Select **Submit service request** and confirm the new request appears in the list.

![Building and inspection date selection for a service request](assets/manual/wf3-02-cus-new-request.png)

*Figure 6.14 — Building and inspection date selection for a service request.*

#### 3.3.2 Manager claims the request, negotiates scope and issues quotation

**Step 2 — Claim the new service request.**

Open **Service requests** in the Manager portal.

1. Select **Claim request** on the new request.

![Manager service request queue and request stages](assets/manual/wf3-claim.png)

*Figure 6.15 — Manager service request queue and request stages.*

**Step 3 — Clarify the scope via Manager Order Chat if needed.**

1. In **Messages**, select the **Customer** tab and open the request thread.

2. Ask about the inspection scope or proposed schedule. The Customer replies in the same request thread from the **Manager** tab in **Messages**.

![Order Chat for a Customer request](assets/manual/wf3-04-mgr-messages.png)

*Figure 6.16 — Order Chat for a Customer request.*

**Step 4 — Follow up on scope questions and attachments in Customer Messages (Web).**

1. Switch between **Manager** and **Inspector** tabs and choose the relevant conversation thread.

2. Review past updates and send follow-up details or attachments in the message panel.

![Customer Messages workspace across Manager and Inspector threads](assets/manual/cus-messages.png)

*Figure 6.17 — Customer Messages workspace across Manager and Inspector threads.*

**Step 5 — Configure checkpoints and issue the VND quotation.**

Open the claimed request. Enter the scope, dates, and price. The quote uses the platform rates in effect when the Manager issues it.

1. Select **Configure items** if the inspection scope needs changes.

2. Select **Save quote** to send it for Customer review. To update a quote while changes are allowed, edit the terms in the quote workspace and select **Save quote changes**. Ask the Customer to open **Review quote** and accept the current version.

![Quotation scope and per-building inspection items](assets/manual/wf3-prepare.png)

*Figure 6.18 — Quotation scope and per-building inspection items.*

#### 3.3.3 Customer reviews and accepts the quotation

**Step 6 — Accept the current quotation on Web.**

Open **Review quote** on the same request. Check the scope, date, and price.

1. Select **Accept quote** and confirm.

![Customer quotation acceptance](assets/manual/wf3-accept-quote.png)

*Figure 6.19 — Customer quotation acceptance.*

#### 3.3.4 Manager records the signed contract, verifies deposit and dispatches the crew

**Step 7 — Record the signed contract and confirm the deposit summary.**

After both parties sign, open **Record contract** in the Manager request workspace.

1. Confirm **Signed scan recorded** and **Download signed contract** once the executed agreement PDF is attached (on pending contracts, use **Upload signed scan** and **Confirm upload** or **Replace signed scan**).

2. As Manager, check the **Contract deposit** rate and amount below the signed contract panel.

As Customer, open **Sign contract** for the same request. Confirm the signed contract is available and check the amount in **Contract deposit**. Select **Pay …% deposit · Sepay VietQR** or **Pay …% deposit · VNPay**, where the button displays your contract rate. Complete checkout and return to the request. Check that the deposit is paid before the Manager continues to **Assign inspector**.

![Manager records the signed agreement and upfront contract deposit summary](assets/manual/wf3-contract.png)

*Figure 6.20 — Manager records the signed agreement and upfront contract deposit summary.*

**Step 8 — Filter eligible partner crews and assign the Inspector and drone.**

Open **Assign inspector** after the contract and upfront deposit are recorded. Review the planned flight window under **Scheduled flight & assignment** and match qualified airframes and pilots.

1. Open **Filters** to narrow available pairs by qualification match, aircraft altitude ceiling, drone capabilities, or Inspector rating.

2. Choose **Select** beside an eligible Inspector and drone pair, then select **Assign occurrence**. Check the assigned team and flight window before the Inspector responds in Workflow 3.

![Filtered partner Inspector and drone selection showing eligible matches](assets/manual/wf3-partners-match.png)

*Figure 6.21 — Filtered partner Inspector and drone selection showing eligible matches.*

#### 3.3.5 Schedule and deposit verification (Customer and Manager)

**Step 9 — Verify the upfront deposit and open the scheduled inspection as Customer.**

1. Open **Scheduled** in the same Customer request and review the crew assignment status.

In **Scheduled inspection**, check the **Assigned** status and the paid deposit badge.

2. Select **Open inspection**.

![Customer request with a paid deposit and an assigned inspection](assets/manual/wf3-07-cus-quote-review.png)

*Figure 6.22 — Customer request with a paid deposit and an assigned inspection.*

**Step 10 — Track scheduled and reassignment-required occurrences in Manager Inspections.**

Open **Inspections** in the Manager portal to monitor dispatch status across all active and settled orders.

1. Use the search box, status dropdown, and sort control to filter inspection occurrences.

2. Check **STAGE** and open the inspection from its row. For a scheduled inspection that needs a new flight window or crew, follow the Manager schedule and crew procedure in Workflow 3. When an unanswered assignment times out and the occurrence returns to dispatch, open the service request and use **Assign inspector** to assign again.

![Manager Inspections list tracking pending, scheduled, reassignment-required, and settled orders](assets/manual/mgr-inspections.png)

*Figure 6.23 — Manager Inspections list tracking pending, scheduled, reassignment-required, and settled orders.*

### 3.4 Workflow 3: Mission Acceptance, Flight Permit, Field Work and AI Findings

Use this flow (`MF3`) with the dispatched Inspector account from Workflow 2. The Inspector accepts the assignment, coordinates site access, submits a valid flight permit (or escalates blockers via **Need help?**), completes pre-flight, flight, and post-flight checklists for Manager audit, uploads evidence, and confirms the AI-assisted findings baseline.

#### 3.4.1 Inspector mission acceptance, calendar and site access

**Step 1 — Open and accept the assigned mission.**

Sign in with the assigned Inspector account. In **Inspections**, open the assigned building and date.

1. Select **Accept mission** when a response is pending.

If you cannot take the assignment, select **Decline mission** and give a reason so the Manager can reassign from **Inspections**.

![Inspector accepts a pending assignment](assets/manual/wf4-accept-mission.png)

*Figure 6.24 — Inspector accepts a pending assignment.*

**Step 2 — Monitor upcoming missions on the Inspection Schedule calendar.**

Open **Inspection Schedule** from the Inspector portal sidebar to review scheduled flight windows.

1. Switch between **Month**, **Week**, **Day**, and **Year** calendar views or select **Today** to return to the current date.

2. Click any scheduled inspection block on the calendar grid to inspect flight windows or open the inspection workspace directly.

![Inspector schedule calendar showing upcoming field missions](assets/manual/wf8-03-ins-schedule-calendar.png)

*Figure 6.25 — Inspector schedule calendar showing upcoming field missions.*

**Step 3 — Confirm site access if needed.**

Open **Messages** from the Inspector portal sidebar or the inspection workspace header.

1. Select the **Customer** or **Manager** tab and choose the matching conversation thread.

2. Confirm the linked building inspection in the context selector at the top right of the chat panel.

3. Attach access pass instructions or type arrival coordinates in the message composer and select **Send**.

![Inspector Messages workspace for site access coordination](assets/manual/wf4-site-access.png)

*Figure 6.26 — Inspector Messages workspace for site access coordination.*

#### 3.4.2 Flight Permit and escalation handling

**Step 4 — Upload and save the self-attested Flight Permit.**

Have the valid permit file ready and confirm that it matches the assigned aircraft serial and planned window. Open **Flight Permit** while the inspection is scheduled.

1. Enter the **Permit number**, **Issuing authority**, and validity window (**Valid from** and **Valid to**).

2. Select **Choose permit file** (PDF, PNG, JPG, or WEBP, up to 25 MB). To update an existing permit later, open **Replace permit** on the saved permit card and select **Choose replacement permit file**.

3. Select **Save flight permit**. If the assigned drone changes or the flight is rescheduled outside the permit window, check the permit status and save a replacement before field work.

![Flight Permit metadata, file upload, and save controls](assets/manual/wf4-permit-form.png)

*Figure 6.27 — Flight Permit metadata, file upload, and save controls.*

**Step 5 — Verify saved Flight Permit details or escalate using Need help?**

Review the saved permit summary on the **Flight Permit** card before proceeding to pre-flight.

1. Check the **Flight permit** details (**Permit Number**, **Issuing Authority**, **Permitted Drone Serial**, **Validity Window**, and **Uploaded File**), or use **View permit document** and **Replace permit** to inspect or update the file.

2. If a valid permit cannot be obtained for the scheduled window or the assignment needs reassignment, select **Need help?**. In **Need help from Manager?**, select **Urgency level** and **Reason**, enter the situation in **Message to Manager**, then select **Send to Manager** to open **Partner Chat**. Ask the Manager to follow the next procedure if the schedule or crew must change.

![Saved flight permit details](assets/manual/ins-ws-permit.png)

*Figure 6.28 — Saved flight permit details.*

#### 3.4.3 Manager changes the schedule or crew

Open **Inspections** in the Manager portal, select the scheduled inspection, and open **Reschedule & Reassign** from the inspection detail when the action is available.

**Step 6 — Change the inspection schedule.**

1. Set **Start date**, **Start time**, **End date**, and **End time**. Use the calendar to check availability and resolve conflicts.

2. Select **Save schedule** to save a change to the flight window. Open the inspection again and check the new schedule.

3. If you also need to replace the Inspector or drone, select **Change crew** before saving.

![Flight-window fields and schedule actions in the Manager inspection detail](assets/manual/wf4-manager-reschedule.png)

*Figure 6.29 — Flight-window fields and schedule actions in the Manager inspection detail.*

**Step 7 — Select a replacement crew when needed.**

1. On the crew selection screen, check the Inspector and drone against the proposed window and look for **Eligible match**.

2. Click **Select** on the chosen pair. Check the window again and select **Save schedule**. Open the updated inspection and confirm the new assignment and schedule. The Inspector checks the assignment and replaces the permit if the drone changed or the new window is outside its validity.

![Selecting a replacement Inspector and drone for the inspection](assets/manual/wf4-manager-change-crew.png)

*Figure 6.30 — Selecting a replacement Inspector and drone for the inspection.*

#### 3.4.4 Field session checklists, telemetry execution and Manager audit

**Step 8 — Complete pre-flight checks and start the session.**

Confirm the permit is saved for the assigned drone and scheduled window. Open **Pre-flight Check**, verify each **Required checks** item, and review any applicable optional checks. Use **Check all** only after verifying the items it will mark. Record any site observations under **Pre-flight note**.

1. Select **Start session & Continue to Flight** after completing the checks.

![Pre-flight checks and weather conditions](assets/manual/wf4-start-session.png)

*Figure 6.31 — Pre-flight checks and weather conditions.*

**Step 9 — Complete Flight Operation and record the flight.**

Open **Flight Operation** in the active session. If you fly with Mission Planner and SmartDroneHub receives telemetry, select **Complete flight** after the sortie. Select **Confirm complete flight** to save the flight report.

1. If live telemetry is unavailable, select **Unable to connect? Import a flight log** to import a flight log from the completed sortie. Use an SRT, CSV, KML, or GPX file up to 15 MB. Check that the flight report appears.

If a supported log is unavailable, select **Declare flight manually**. Choose **Reason for no live tracking**, enter **Estimated flight duration (minutes)** and **Field note**, and add the estimated maximum altitude if known. Tick the declaration confirmation and select **Save manual declaration**.

Once the workspace has a flight record, select **Continue to Post-flight & Items**. For a re-inspection, select **Continue to Post-flight Check**.

![Live SmartDroneHub telemetry from a simulator during an active session](assets/manual/wf4-06-ins-flightsession.png)

*Figure 6.32 — Live SmartDroneHub telemetry from a simulator during an active session.*

**Step 10 — Complete the post-flight checklist and close the session.**

1. Verify that **Post-flight & Items** is the active workspace step.

2. Complete the **Post-flight completion checklist** and mark the **Target Building Inspection Items** you verified.

If a building item or required check is unchecked, explain why in **Session notes**. Select **Complete session & Continue to Evidence** to close the session. For a re-inspection, select **Complete session & Continue to Defect Verification**.

If field work cannot continue, open **Abort session**, enter the reason and confirm with **Abort session**. Contact the Manager if the inspection needs a new schedule or crew.

![Checked building inspection items and evidence requirements](assets/manual/wf4-07-ins-postflight.png)

*Figure 6.33 — Checked building inspection items and evidence requirements.*

When the workspace allows updates to a completed session, use **Save changes & Continue to Evidence** on **Post-flight & Items**. To add a flight log while the inspection is still at **Field Completed**, return to **Flight Operation**.

**Step 11 — Audit the permit and flight record as Manager.**

1. Open **Field & Evidence Audit** in the Manager inspection workspace.

Check the permit details under **Flight Permit**.

2. Select **Show flight report** to review the recorded flight.

![Manager audit of the permit and flight record](assets/manual/wf4-08-mgr-audit.png)

*Figure 6.34 — Manager audit of the permit and flight record.*

#### 3.4.5 Field evidence upload, AI defect detection and findings confirmation

**Step 12 — Upload and organize inspection photo and video captures.**

After completing the field session, open **Field Evidence** with the inspection captures ready.

1. In **Field Evidence**, choose an **Upload category** (or keep **Others (Uncategorized)**), select **Choose files**, and then select **Upload**. Images and PDFs may be up to 10 MB and MP4 videos up to 2 GB.

2. Review uploaded items in the **Evidence register** using the category scope tabs, search field, or type and status filters. Open a capture to inspect it, update its category with **Move to category**, check its map pin with **View on map**, or wait for video processing and select **Retry processing** if needed.

![Evidence upload and categorized captures register](assets/manual/wf5-01-ins-evidence.png)

*Figure 6.35 — Evidence upload and categorized captures register.*

**Step 13 — Filter captures and run batch AI defect detection.**

In **Defect Findings**, use the category tabs, **Search captures & findings**, and status pills (**All active**, **Unconfirmed**, **Confirmed**, or **Removed**) to focus the workspace.

1. Select **Analyze all images** to run detection on eligible photos.

*Optional:* When findings are present, select **Draft all notes** if you want suggested technical notes for them. Review the evidence yourself before accepting a detection or an AI-drafted note.

![Batch detection and note drafting controls](assets/manual/wf5-02-ins-findings-toolbar.png)

*Figure 6.36 — Batch detection and note drafting controls.*

**Step 14 — Compare detected regions and decide each suggested finding.**

1. Turn on **Show detected regions** to compare the marked region with the evidence photo.

2. Select **Confirm**, **Edit**, or **Remove** on the finding.

*Optional:* Select **Draft note with AI** and review the note and any **References** before saving. Use **Move to category** or **Location** on the capture header to update its category or coordinates.

To add a missed defect, select **Add manual finding** on its capture. Enter the **Defect label**, **Severity**, and **Note**, then select **Save finding**. To change its linked capture, select **Edit**, choose the file in **Evidence**, and select **Save correction**.

![Photo and confirmed finding in the inspection workspace](assets/manual/wf5-03-ins-findings-card.png)

*Figure 6.37 — Photo and confirmed finding in the inspection workspace.*

**Step 15 — Confirm the findings baseline and proceed to report.**

1. Check the **Confirmed** findings under each capture. Resolve any **Unconfirmed** suggestions.

2. Once field work is complete and evidence is available, select **Continue to Report** to confirm the findings and open **Review & Submit**. If there are no findings, review the confirmation and select **Confirm and continue**.

![Findings associated with the evidence submitted for review](assets/manual/wf5-04-ins-findings-confirm.png)

*Figure 6.38 — Findings associated with the evidence submitted for review.*

### 3.5 Workflow 4: Report Publication, Settlement & Re-Inspection

Start when the Inspector has confirmed the findings in Workflow 3. The Inspector submits the report for Manager review. After publication, the Customer reviews and accepts the report and pays the balance. The Manager verifies Customer settlement before paying the Inspector. Use the refund, re-inspection, and rating steps when they apply.

#### 3.5.1 Inspector submits report and Manager publishes deliverable

**Step 1 — Review the report summary and submit for review.**

In **Review & Submit**, check the findings and flight operations previews, and verify the AI executive summary against the uploaded evidence.

1. Select **Submit for review**, then **Confirm and Submit**. Verify that the report is **Submitted**.

If the Manager returns the deliverable with feedback, address the return reason, revise the report, and submit again.

![Inspector submission action in the report preview](assets/manual/wf6-submit-report.png)

*Figure 6.39 — Inspector submission action in the report preview.*

**Step 2 — Review and publish the submitted report as Manager.**

Open the submitted report from **Inspections → Report Decision** (`Step 2` in **Inspection review**) and audit the deliverable against the evidence.

1. Approve and publish the report directly to the Customer with **Approve report**, or return it with **Return with reason**.

![Manager report decision controls](assets/manual/wf6-decision.png)

*Figure 6.40 — Manager report decision controls.*

#### 3.5.2 Customer reviews, accepts and pays for the report

**Step 3 — Open the published report on Customer Web.**

In the Customer web portal, open **Inspections**.

1. Use the search box, status filter dropdown, and sort controls to locate inspections ready for acceptance or payment.

2. Select an inspection row marked **Published** and open **Inspection Report**. Review the findings and **AI Executive Summary**, and select **Download report** when you need the published PDF.

![Customer inspection list and progress by stage](assets/manual/wf6-04-cus-inspections.png)

*Figure 6.41 — Customer inspection list and progress by stage.*

**Step 4 — Accept the published report on Customer Web.**

1. If the report needs revision, select **File a dispute / Request clarification** before accepting. Explain what needs clarification and select **Submit dispute request**. The Inspector revises and resubmits the returned report for Manager review. Reopen the published revision before accepting. If the report has reached its limit of two clarification requests, contact the Manager.

2. Otherwise select **Accept Report**, then **Confirm & Accept Report** to unlock payment.

**Step 5 — Pay the remaining service fee via Sepay VietQR or VNPay.**

Open **Service Payment** after accepting the report. Check **Amount to pay** and the **Pay by** date when shown. The balance reflects the confirmed deposit against the contract total. Select **Download payment notice (PDF)** if you need a copy before paying.

1. Choose **Pay with VietQR (Sepay)** or **Pay with VNPay** and follow the gateway instructions.

![Payment options after report acceptance](assets/manual/wf6-pay-options.png)

*Figure 6.42 — Payment options after report acceptance.*

**Step 6 — Verify payment confirmation and download the receipt on Web.**

1. Check **Payment confirmed** and verify the recorded gateway method and order reference.

2. Select **Download payment receipt (PDF)** if you need a copy.

![Confirmed Customer payment and receipt download](assets/manual/wf6-05-cus-report-pay.png)

*Figure 6.43 — Confirmed Customer payment and receipt download.*

**Step 7 — Audit Customer payment and deposit records in Payment history.**

Open **Billing & Payments** in the Customer web portal to review deposits and final settlements.

1. Review the **Contract deposits (upfront)** register for deposit method, confirmed timestamp, and gateway reference (scroll down for **Flight settlements**).

2. Use **View receipt**, **Download**, or **Open contract** on any row to retrieve official payment proof or jump back to the signed agreement.

![Customer payment history and deposit receipt actions](assets/manual/wf6-06-cus-finance.png)

*Figure 6.44 — Customer payment history and deposit receipt actions.*

#### 3.5.3 Manager settlement reconciliation, Inspector payout and three-bucket refunds

**Step 8 — Verify Customer Settlement against the inspection invoice.**

After Customer payment completes, open **Customer Settlement** (`Step 3` in **Inspection review**).

1. Open **Customer Settlement** in the Manager inspection workspace.

Compare the recorded acceptance and **Customer paid** summary with the **Service invoice**.

2. Select **Download receipt (PDF)** when you need the receipt for reconciliation.

![Manager view of Customer settlement and invoice details](assets/manual/wf6-07-mgr-settlement.png)

*Figure 6.45 — Manager view of Customer settlement and invoice details.*

**Step 9 — Reconcile deposits, remaining settlements, and commission in Revenue & cashflow.**

Open **Finance & payouts** and select **Revenue & cashflow**.

1. Use the **Type** filter across `All types`, `Contract deposits (30%)`, and `Remaining settlements`, alongside status or method dropdowns, to isolate specific cash inflows.

2. Inspect **Collected** cash, **Platform commission**, and row action icons to view receipts or open linked transaction details.

![Manager revenue ledger with Type filter and transaction breakdown](assets/manual/wf6-08-mgr-finance-history.png)

*Figure 6.46 — Manager revenue ledger with Type filter and transaction breakdown.*

**Step 10 — Disburse the Inspector payout via SePay VietQR.**

After **Customer Settlement** shows **Customer paid**, select **Continue to Inspector Payout** to open Step 4 in **Inspection review**. Open **Finance & payouts** and select **Inspector payouts** at any time to filter payout batches or click **Details** to verify transfer status.

Check the contract value and commission in **Payout breakdown**, then verify the **Recipient bank account** details.

1. Confirm the **Inspector net payout** amount.

2. Select **Pay Inspector via SePay (VietQR)** to open the transfer details.

![Inspector payouts and transfer eligibility](assets/manual/wf6-payout.png)

*Figure 6.47 — Inspector payouts and transfer eligibility.*

**If the Customer invoice is overdue:** Open **Inspector Payout**. After the platform transfers the full **Inspector net payout**, select **Record advance payout**. Check **Advance amount (VND)**, enter **Transfer reference** and **Reason**, then select **Save advance payout**. The action records a transfer; it does not send money. When the Customer later pays, check the recovered amount and confirm **Remaining to pay Inspector** is zero.

**Step 11 — Transfer the ordinary payout and check confirmation.**

1. In **Inspector payout VietQR**, verify the **Transfer amount** and recipient details, then scan the code from your banking app. If the QR is unavailable, enter the displayed bank details and amount in your banking app.

2. Keep the **Transfer content** unchanged so SePay can match the transfer.

3. After you transfer, wait for SePay confirmation or select **Check payout status**. The figure masks the QR code, account number, and transfer content.

**Step 12 — Verify the settled Inspector payout reference.**

After disbursement completes, confirm the settled payout record on **Inspector Payout** (`Step 4`).

1. Confirm step progress shows **Inspector Payout** completed.

2. Check the recorded reference in the **Inspector payout settled** banner. Match the bank details and the **Inspector net payout** to your transfer record.

![Settled payout and commission breakdown](assets/manual/wf7-03-mgr-payout-ws.png)

*Figure 6.48 — Settled payout and commission breakdown.*

**Step 13 — Process a refund when a refund is due.**

For a refund on an eligible occurrence, open **Customer Settlement**. Select **Refunds & adjustments** after payment or **Collection & refund controls** when that action is available.

1. Review the **Customer paid** amount, payment method, and **Total paid** summary banner at the top of the modal.

2. Enter **Refund amount (per contract)** and **Request reference**. Select **Reason code** and **Service stage**, then enter `Contract clause/reference`, **Supporting evidence reference**, and **Case details / reason**. If the Inspector payout is already paid, enter **Inspector receivable plan** and **Platform absorbed plan** so their sum equals the refund. Select **Initiate refund**.

An initiated refund can hold an unsettled Inspector payout. Transfer the refund externally and return to the refund entry. Enter **Inspector payout reduction**, **Platform commission adjustment**, and **Platform absorbed amount** so the total equals the refund. Enter the **External transfer reference**, select **Record completed transfer**, and verify the refund is completed. If a receivable remains and you receive a recovery payment, enter the amount, external reference and note in the receivable entry and select **Record recovery**.

![Customer payment details and fields for initiating a refund](assets/manual/wf7-02-mgr-refund-3bucket.png)

*Figure 6.49 — Customer payment details and fields for initiating a refund.*

#### 3.5.4 Post-remediation re-inspection and Inspector rating

**Step 14 — Schedule a post-remediation re-inspection after Customer settlement.**

After site repairs, open **Service Payment** on the original paid inspection with confirmed defects. In **Post-Remediation Re-inspection**, select **Schedule Re-inspection**.

1. Verify that the dialog links to the source inspection record cleanly.

2. Select one-time or recurring cadence, pick an **Inspection date** honoring the platform minimum lead-time rule (20 days by default), and select **Submit service request**.

![Post-remediation re-inspection request linked to a settled inspection](assets/manual/wf8-01-schedule-reinspection.png)

*Figure 6.50 — Post-remediation re-inspection request linked to a settled inspection.*

#### 3.5.5 Inspector verifies the original defects

After the request is quoted and dispatched, complete the field work from Workflow 3. In **Defect Findings**, open the verification section for the re-inspection and repeat the following for each original defect.

1. Compare the original evidence with the new observation. Select **Upload drone photo** to attach a new image, or use the **Or select existing capture** list to pick a capture from this re-inspection.
2. Select **Verification resolution**. Choose **Resolved** only with fresh evidence of the repair. For **Unresolved** or **Inconclusive**, include a fresh capture or enter **Inspector field verification notes**.
3. Select **Save verification** and check that the result is saved for the defect. After evaluating every target defect, continue to the report and follow this flow for submission and publication. If a **Resolved** result expires before publication, verify the defect again with fresh evidence.

**Step 15 — Rate Inspector performance across platform criteria.**

Once the inspection report is published and the inspection is complete, open the Customer workspace and select **Rate Inspector**. To amend an existing rating, select **Edit rating** within seven days of submitting it.

1. Rate **Overall** satisfaction together with active platform criteria such as **Communication**, **Professionalism**, and **Evidence & report**.

2. Enter optional written feedback and select **Submit rating** (Managers rate timeliness, technical accuracy, and SOP safety separately).

![Customer Inspector rating dialog displaying Admin-configured criteria](assets/manual/wf8-02-rate-inspector.png)

*Figure 6.51 — Customer Inspector rating dialog displaying Admin-configured criteria.*

### 3.6 Platform Administration

Sign in as an Administrator and go to the task you need. Settings in this section apply across the platform.

#### 3.6.1 Platform telemetry dashboard and user account management

**Step 1 — Monitor platform metrics and live service status telemetry.**

Open **Dashboard** in the Administrator portal to verify platform KPIs and service health.

1. Track **Active users**, **Applications awaiting review**, **AI detections this month**, and cumulative **Platform volume**.

2. Check live service status indicators for backend services, AI Vision inference, object storage, and flight telemetry readiness to check which services are available.

![Administrator dashboard with application, volume and detection totals](assets/manual/wf9-01-adm-dashboard.png)

*Figure 6.52 — Administrator dashboard with application, volume and detection totals.*

**Step 2 — Provision and manage user accounts across platform roles.**

Open **Accounts & partners** and select **Platform accounts**.

1. Select **New account** to provision platform accounts (Admin, Manager, Customer, or Inspector).

2. Search by name or email, filter by role or account status, and select **Manage** on any directory row to inspect details or adjust account access.

![Platform accounts directory showing role filters and provisioning controls](assets/manual/wf9-06-adm-platform-accounts.png)

*Figure 6.53 — Platform accounts directory showing role filters and provisioning controls.*

#### 3.6.2 Global financial rates and AI threshold settings

**Step 3 — Configure deposit, commission, and payment terms.**

Open **Platform settings**, then select **Finance & Commission**.

1. Review **Contract Deposit Rate (%)** and **Commission Rate (%)** in the **Sample Settlement Breakdown**.
2. Enter a whole number from 1 to 365 in **Payment Term (days)**. The default is 7 calendar days.
3. Select **Save changes**, then **Confirm save**. The term applies to reports accepted after saving. Existing invoice deadlines stay unchanged.

![Finance & Commission tab with deposit rate, commission rate, and live settlement breakdown](assets/manual/wf9-02-adm-finance-settings.png)

*Figure 6.54 — Finance & Commission tab with deposit rate, commission rate, and live settlement breakdown.*

**Step 4 — Tune AI auto-confirm threshold and inspect model confidence metrics.**

Open **Platform settings → AI & Model Performance** (after reviewing **Operations & Dispatch** and **Inspector Ratings** tabs as needed).

1. Enable **AI Auto-Confirm Threshold**, move the slider (`50%` to `100%`, default `70%`), and select **Save threshold**.

2. Review **AI Model Performance & Confidence** acceptance rates across confidence bands and defect classes to decide whether auto-confirm sensitivity should be raised or lowered.

![AI & Model Performance threshold configuration and detection breakdown](assets/manual/wf9-04-adm-ai-settings.png)

*Figure 6.55 — AI & Model Performance threshold configuration and detection breakdown.*

#### 3.6.3 Aviation document, licence class and asset catalogs

**Step 5 — Maintain the aircraft documentation catalog.**

Use this catalog to set which supporting documents Inspectors must provide when registering drones.

1. Open the **Drone Documents** tab under **Drone & Flight config** (use **Add Document** to define new types).

2. Review each document code, **REQUIREMENT** (`Required` or `Optional`), and **STATUS** (`Active` or `Inactive`).

![Administrator Drone Documents catalog defining required and optional onboarding files](assets/manual/adm-flight-config-documents.png)

*Figure 6.56 — Administrator Drone Documents catalog defining required and optional onboarding files.*

**Step 6 — Inspect and maintain configured UAV pilot licence classes.**

1. Open the **UAV License Classes** tab (use **Add license class** to configure a new class).

2. Check class names, regulatory descriptions, and active status used by onboarding and dispatch checks.

![Administrator UAV License Classes table governing pilot qualifications](assets/manual/adm-license-classes.png)

*Figure 6.57 — Administrator UAV License Classes table governing pilot qualifications.*

**Step 7 — Manage authorized asset categories and default checkpoints.**

Open **Asset catalog** in the Administrator portal.

1. Filter asset categories by search text, checkpoint status, or sort order.

2. Review category codes and default checkpoint counts, or click **Manage** to inspect category rules.

![Administrator asset catalog with default inspection checkpoint counts](assets/manual/adm-asset-catalog.png)

*Figure 6.58 — Administrator asset catalog with default inspection checkpoint counts.*

#### 3.6.4 System audit verification

**Step 8 — Review administrative and operational activity logs.**

Open **Audit & logs** and select **Activity log** for account provisioning, policy changes, and partner approvals.

1. Filter logs by actor or target query, **Action**, **Outcome**, or **Time range**.

2. Scan the chronological audit table to verify who performed an action and whether it succeeded.

![Administrator audit logs showing actor filters and chronological event history](assets/manual/adm-audit-logs.png)

*Figure 6.59 — Administrator audit logs showing actor filters and chronological event history.*

### 3.7 Customer Mobile Workflow

Sign in with your Customer account. Use the same building and inspection date to identify the order throughout this workflow.

**Step 1 — Review your inspection overview.**

1. Check **Customer Overview** for current work.

2. Open **Payment & Finance History** to review payments.

![Review your inspection overview](assets/manual/mob-home.png)

*Figure 6.60 — Review your inspection overview.*

**Step 2 — Find a service request.**

1. Tap **Requests** and select **Open**.

2. Enter part of the building name to find an existing request. To start another request, tap **New service request**.

![Find a service request](assets/manual/mob-requests.png)

*Figure 6.61 — Find a service request.*

**Step 3 — Track field work.**

1. Tap **Inspections** and choose an inspection.

2. Under **Tracking**, check **Inspection lifecycle** and **Field sessions**.

![Track field work](assets/manual/mob-inspection-detail.png)

*Figure 6.62 — Track field work.*

**Step 4 — Read the official report.**

1. Tap **Report** and review the **AI Executive Summary**.

2. Compare **Key highlights** and **Recommended actions** with **Matched cases & standards**. Tap **Download official PDF** to keep a copy.

![Read the official report](assets/manual/mob-inspection-report.png)

*Figure 6.63 — Read the official report.*

**Step 5 — Review settlement and receipts.**

1. Tap **Settlement**. When a report awaits your decision, select **Accept report** or **Request clarification**.

2. After payment, check **Paid** and the **Service invoice**. Tap **Receipt PDF** to download your receipt. Use **Rate Inspector** to give feedback.

![Review settlement and receipts](assets/manual/mob-inspection-settlement.png)

*Figure 6.64 — Review settlement and receipts.*
