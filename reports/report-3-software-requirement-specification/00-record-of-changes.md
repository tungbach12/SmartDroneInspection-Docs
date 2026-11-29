---
title: "Report 3 - Record of Changes"
document_type: report3-srs-section
weight: 5
source: "report3-software-requirement-specification.docx"
---

# I. Record of Changes

| Date | A* M, D | In charge | Change Description |
| --- | --- | --- | --- |
| 15 Oct 2026 | A | Project Team | Initial Software Requirement Specification covering FE-01 to FE-24, user roles, business rules, and non-functional requirements. |
| 27 Nov 2026 | M | Project Team | Final release revision covering Inspector withdrawal recovery, self-attested flight permits, re-inspection workflow, and SRS terminology alignment. |
| 27 Nov 2026 | M | Project Team | Added detailed core use-case specifications, Customer mobile screen inventory, lifecycle state-transition matrix, verifiable operational threshold table, structured IEEE-style external interfaces, and Vietnamese UAV regulatory reference mapping. |
| 27 Nov 2026 | M | Project Team | Made Service Request minimum scheduling lead time Admin-configurable (`0–365` calendar days, default `20`) via Platform Operations Settings (`V81`) and exposed `GET /api/v1/contracts/requests/scheduling-policy` for Web and Mobile clients (`BR-18`, `FE-08`). |
<<<<<<< HEAD
| 29 Nov 2026 | M | Project Team | Required front and back citizen ID (CCCD) photo uploads on Partner Inspector onboarding with scoped review visibility and scan cleanup on rejection (`FE-02`), removed Google sign-in from shared Web authentication forms, and restricted Web Inspector registration verification codes to Email (`FE-01`). |
| 29 Nov 2026 | M | Project Team | Added Admin-configurable non-refundable online contract deposit (`0.00%–100.00%`, default `30.00%`) via Sepay VietQR or VNPay before crew dispatch, official PDF deposit receipt preview and download, consolidated deposit history, Customer crew-dispatch notifications and waiting guidance, and full cancellation of contracted requests when all occurrences are cancelled (`FE-05`, `FE-09`, `FE-12`). |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

*A - Added M - Modified D - Deleted
