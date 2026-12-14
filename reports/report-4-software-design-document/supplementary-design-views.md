# Supporting design views

[System design](01-system-design.md) · [Database design](02-database-design.md) · [PostgreSQL schema](../../diagrams/smartdrone-physical-erd.dbml)

## Record Access and Private Media

![Record Access and Private Media](assets/diagrams/arch-access-and-media.png)

*Figure S.1 Record Access and Private Media*

**Access decisions**

| Control Layer | Decision | Enforcement |
| :--- | :--- | :--- |
| Record scope | May the caller open this record? | The backend checks Customer ownership, Inspector assignment or staff access against the current record. |
| Media ticket | Which file may the viewer open? | The backend binds the ticket to the viewer, evidence item and requested variant. |
| Content stream | Is the request still authorized? | The stream endpoint checks the ticket and current scope before serving a byte range. |

## Background Events and Processing

![Background Events and Processing](assets/diagrams/arch-background-processing.png)

*Figure S.2 Background Events and Processing*

**Processing boundaries**

| Pipeline Stage | Trigger | Result |
| :--- | :--- | :--- |
| Notification delivery | Committed workflow event | The listener deduplicates delivery by recipient and event identity. |
| Video processing | Committed evidence upload | The worker records the result of transcoding. A failed job retains its source for retry. |
| Case indexing | Publication of findings | The case service prepares reference material for retrieval in FE-17. |

## Platform Governance and Analytics

| Workspace | Backend responsibility | Design rule |
| :--- | :--- | :--- |
| Platform Users | Manages accounts, roles, account status, and password resets. | Account operations enforce the caller's role and target account scope. |
| Audit Logs | Lists and searches recorded audit events. | The Admin interface reads events for traceability. |
| Operations Settings | Stores assignment acceptance time, request lead time, and API timeout settings. | Request and assignment flows use the relevant operations policy. |
| Finance and Commission | Stores platform finance policy and available payment gateways. | Accepted terms retain the rates that apply to the visit. |
| Contract Templates | Versions agreement files by contract type. | One active version supplies each type of agreement. |
| Media and Compression | Defines image and video processing settings. | The media services apply the configuration when preparing evidence. |
| AI and Model Performance | Stores the detection confirmation threshold and exposes model analytics. | The findings service applies the saved policy when it processes candidates. |
| Admin and Manager Dashboards | Aggregate platform and operational metrics for the staff role. | The dashboard service selects an analytics view from the caller's assigned roles. |
| Customer Dashboard | Summarizes buildings, inspections, findings, and payments for the owning Customer. | Queries are scoped by Customer ownership. |
| Inspector Dashboard | Summarizes assigned inspections, related evidence, and findings. | Queries use the signed-in Inspector's assignment. |

## Logical data views

![Logical ERD 1: Users, Onboarding & Governance](assets/diagrams/erd-logical-1-users-governance.png)

*Figure S.3 Accounts and Governance*

![Logical ERD 2: Assets, Drones & Platform Configuration](assets/diagrams/erd-logical-2-assets-drones-config.png)

*Figure S.4 Buildings, Drones, and Settings*

![Logical ERD 3: Service Requests, Dispatch & Field Operations](assets/diagrams/erd-logical-3-requests-field-ops.png)

*Figure S.5 Requests, Dispatch, and Field Work*

![Logical ERD 4: Evidence, AI & Inspection Reports](assets/diagrams/erd-logical-4-evidence-ai-reports.png)

*Figure S.6 Evidence, Findings, and Reports*

![Logical ERD 5: Finance, Refunds & Receivables](assets/diagrams/erd-logical-5-finance-refunds.png)

*Figure S.7 Payments, Payouts, and Refunds*

![Contract templates and request drafts](assets/diagrams/erd-logical-6-contracts.png)

*Figure S.8 Contract Templates and Request Drafts*

A template version identifies the approved source document. Draft versions identify the files prepared for a specific request. A request points to the current draft for quick retrieval, while the draft history retains the template used for each generated version. The creator and deletion references identify the responsible accounts.

![Media requirements across catalog, quotation and inspection](assets/diagrams/erd-logical-7-media-requirements.png)

*Figure S.9 Quote Items and Inspection Requirements*

A catalog item supplies the initial minimum counts. The quote records a separate agreement for each selected building. The inspection stores its requirements as a snapshot. The catalog supplies defaults through application logic, so the inspection can retain agreed counts independently of subsequent catalog edits.

## Entity State Lifecycles

### 1. Service Request State Diagram

![Service Request State Model](assets/diagrams/state-service-request.png)

*Figure S.10 Service Request State Diagram*

The request is the commercial record shared by all scheduled visits. The Manager revises the current quotation until the Customer accepts its terms. A unique request reference limits each request to one quote row. A separate uniqueness rule prevents the same building from appearing twice in the request’s building list.

Acceptance fixes the commercial terms and creates the visit schedule. Recording a signed agreement satisfies the document requirement. The deposit and assignment checks still apply to individual visits. The request reflects the aggregate assignment outcome, so an unassigned visit can require further action even when another visit already has a crew.

### 2. Scheduled Occurrence State Diagram

![Scheduled Occurrence State Model](assets/diagrams/state-occurrence.png)

*Figure S.11 Scheduled Occurrence State Diagram*

Each visit has a stable index within its request. A unique pair of request ID and occurrence index prevents duplicate visit numbers. A separate unique inspection reference ensures that a dispatched inspection can belong to only one occurrence.

An Inspector may decline an offered visit or let its acceptance window expire. The Manager can then make a fresh assignment against the same occurrence. This retains the visit’s identity and financial references. Cancelling a visit closes that occurrence while the service evaluates the remaining schedule separately.

### 3. Inspection State Diagram

![Inspection State Model](assets/diagrams/state-inspection.png)

*Figure S.12 Inspection State Diagram*

Dispatch creates a scheduled inspection. Assignment acceptance controls who can enter field work. The permit belongs to the inspection, and a unique inspection ID prevents parallel permit records for the same visit. A drone change or a schedule outside the document’s validity period requires a fresh permit check.

The inspection reaches field completion when a session completes. Report preparation requires active evidence and a confirmed findings baseline. A re-inspection also requires an assessment of each targeted defect. A return or withdrawal makes revision possible, while publication makes the deliverable available for Customer review.

### 4. Field Session State Diagram

![Field Session State Model](assets/diagrams/state-field-session.png)

*Figure S.13 Field Session State Diagram*

A session identifies one period of field work. Its flights have separate identifiers, allowing the Inspector to record several flights against one set of session checklists. Completing a flight records flight-level data. Completing the session records the outcome of the field visit.

An abort records a reason. If another session already completed, the inspection retains that earlier field result. Otherwise the inspection returns to the schedule. This distinction allows the Manager to recover an interrupted attempt while preserving completed work and its evidence.

### 5. Report Version State Diagram

![Report Version State Diagram](assets/diagrams/state-inspection-report.png)

*Figure S.14 Report Version State Diagram*

The pair of inspection ID and version number uniquely identifies a report version. The author can withdraw a submission for revision. The Manager can return the submitted version with a reason. Resubmission presents the revised content for review, and approval publishes the reviewed document.

A Customer clarification reopens the published version and increments the count on the inspection. The limit therefore applies across versions. The service checks ownership, acceptance, payment and the two-request limit before recording the reason. A subsequent publication supersedes any other currently published version for that inspection.

### 6. Customer Payment State Diagram

![Customer Payment State Diagram](assets/diagrams/state-service-payment.png)

*Figure S.15 Customer Payment State Diagram*

A payment shares its occurrence key with the invoice. The invoice records the commercial snapshot. The payment tracks the amount due, active gateway order and settlement result. The Customer’s acceptance of the published deliverable starts the payment window.

A change of gateway affects the unpaid order. Processing an incoming event requires the current order reference and expected amount. A partial unique index on the gateway and external transaction ID protects against repeated provider references when an external ID is present. An overdue reminder leaves the balance outstanding.

### 7. Inspector Payout State Diagram

![Inspector Payout State Model](assets/diagrams/state-inspector-payout.png)

*Figure S.16 Inspector Payout State Diagram*

An Inspector payout shares the invoice’s occurrence key and identifies the Inspector entitled to the transfer. The Customer payment and Inspector transfer are separate financial events. Confirming Customer settlement makes the payout eligible when refund checks permit release.

An initiated refund can place an unpaid payout on hold. The service evaluates all outstanding refunds for that occurrence before restoring eligibility. A unique non-null payout order code distinguishes transfer attempts for reconciliation. A completed transfer retains its recorded amount and reference.

### 8. Video Upload Session State Diagram

![Video Upload Session State Diagram](assets/diagrams/state-evidence-upload-session.png)

*Figure S.17 Video Upload Session State Diagram*

A multipart upload and the resulting evidence have different responsibilities. The upload session tracks the transfer and its progress. The evidence record identifies the file attached to the inspection and its processing result. The distinction lets a retry target the processing stage after the original file has arrived.

An open session exposes uploaded part numbers so the client can send missing parts. The storage service verifies the assembled video before the application saves evidence. Expiry and cancellation abort the multipart upload. The worker records the processing result. The Inspector can retry a failed transcode for the saved evidence.

### 9. Service Refund State Diagram

![Service Refund State Diagram](assets/diagrams/state-service-refund.png)

*Figure S.18 Service Refund State Diagram*

A refund references the payment for one occurrence. The initiating account records the request. Completion records the transfer reference and allocation, while cancellation records a reason and the responsible account. A case-insensitive unique index prevents reuse of a supplied request reference with a different letter case.

Allocation separates the platform commission, the Inspector’s share and the amount absorbed by the platform. A partner amount requiring recovery creates a receivable. Each recovery entry records part of that obligation, allowing a reviewer to reconcile repayments against the original refund.

Reconciliation records missing allocations on a completed refund. Completion, cancellation, and reconciliation recheck the unpaid payout hold against all initiated refunds and completed refunds awaiting allocation.
