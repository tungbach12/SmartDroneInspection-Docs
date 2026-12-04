# FE-19 to FE-24 Web run

Playwright ran the 19 cases in Chromium on 3 December 2026. The local QA app used Web revision `7f13da8` and backend revision `30a56b9`, with an isolated copy of the QA database. Before each case, the run set up the required data; the browser performed the test actions. Only Round 3 was run for these cases.

| Case | Result | Observed on the Web app |
| --- | --- | --- |
| TC-19-01 | Passed | The selected report downloaded as a PDF. |
| TC-19-02 | Passed | The confirmation said the clarification was sent and the report was returned for revision. |
| TC-19-03 | Passed | Inspection Report showed Accepted after confirmation. |
| TC-20-01 | Passed | Paid & Fulfilled appeared after a simulated inbound Sepay confirmation in local QA. |
| TC-20-02 | Passed | The official VNPay sandbox confirmed a 7,700,000 VND test payment. Service Payment showed Paid & Fulfilled and Paid via VNPay. |
| TC-20-03 | Passed | The Sepay dialog showed 7,700,000 VND due after the deposit. |
| TC-21-01 | Passed | The report was accepted on Dec 3. Service Payment showed Pay by Dec 18, 2026. |
| TC-21-02 | Passed | The downloaded Payment notice showed 7,700,000 VND as Amount due. |
| TC-21-03 | Passed | The downloaded Payment receipt showed 11,000,000 VND total paid, 7,700,000 VND final payment, and the confirmation time. |
| TC-22-01 | Passed | Inspector Payout showed that Customer settlement was required. The Sepay payout button was absent. |
| TC-22-02 | Passed | The missing bank details warning appeared, and the Sepay payout button was disabled. |
| TC-22-03 | Passed | Inspector payout settled appeared after a simulated outgoing Sepay confirmation in local QA. |
| TC-23-01 | Passed | Initiating the refund displayed the Inspector payout hold warning. |
| TC-23-02 | Passed | 500,000 VND enabled Initiate refund. Replacing it with 600,000 VND showed the limit error and disabled the button. |
| TC-23-03 | Passed | The refund showed COMPLETED after the three allocations and the synthetic transfer reference were recorded. |
| TC-23-04 | Passed | Recording a 40,000 VND test collection reduced the outstanding balance from 100,000 to 60,000 VND. |
| TC-24-01 | Passed | Create inspection request opened and showed the source inspection link. No request was submitted. |
| TC-24-02 | Passed | Defect Verification kept the RESOLVED verdict and the selected session photo after reload. |
| TC-24-03 | Passed | The page asked for a fresh photo. The saved verdict stayed unchanged. |

Sepay's incoming and outgoing confirmations were simulated in the isolated application; the run did not use Mock pay or verify that a bank could scan the QR image. The refund and recovery used synthetic transfer references. The VNPay transaction used sandbox data. Screenshots and downloaded PDFs were saved in the local QA run folder. No real money moved and no production records were changed.
