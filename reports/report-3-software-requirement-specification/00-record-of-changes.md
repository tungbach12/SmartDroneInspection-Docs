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
| 27 Nov 2026 | M | Project Team | Made Service Request minimum scheduling lead time Admin-configurable (`0–365` calendar days, default `20`) via Platform Operations Settings and exposed the live lead-time policy cleanly across Web and Mobile clients (`BR-18`, `FE-08`). |
| 29 Nov 2026 | M | Project Team | Required front and back citizen ID (CCCD) photo uploads on Partner Inspector onboarding with scoped review visibility and scan cleanup on rejection (`FE-02`), removed Google sign-in from shared Web authentication forms, and restricted Web Inspector registration verification codes to Email (`FE-01`). |
| 29 Nov 2026 | M | Project Team | Added Admin-configurable non-refundable online contract deposit (`0.00%–100.00%`, default `30.00%`) via Sepay VietQR or VNPay before crew dispatch, official PDF deposit receipt preview and download, consolidated deposit history, Customer crew-dispatch notifications and waiting guidance, and full cancellation of contracted requests when all occurrences are cancelled (`FE-05`, `FE-09`, `FE-12`). |
| 29 Nov 2026 | M | Project Team | Clarified that the Manager and Admin Web settlement card omits the VAT row without changing stored invoice rates, the order total, or payment PDFs (`FE-21`). |
| 30 Nov 2026 | M | Project Team | Clarified final payment validation against the exact remaining balance after a confirmed deposit, and replaced Customer Mobile fixed-percentage wording with localized `Amount due` (`FE-20`, `FE-21`). |
| 30 Nov 2026 | M | Project Team | Updated payment PDFs to show stored totals and confirmed deposit breakdown without VAT rows, with Vietnamese text preserved (`FE-21`). |
| 30 Nov 2026 | M | Project Team | Aligned `FE-18`, `FE-20` to `FE-22`, `UC-17` to `UC-19`, and `BR-46` with the operating flow: publish first, settle the Customer balance, then disburse Inspector payout. |
| 30 Nov 2026 | M | Project Team | Clarified the Web collection amount after deposit, percentage-free Customer balance label, and publication-before-payout guidance (`FE-18`, `FE-20`–`FE-22`). |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

*A - Added M - Modified D - Deleted
