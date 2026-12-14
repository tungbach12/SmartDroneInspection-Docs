---
title: "Report 3 - Product Overview"
document_type: report3-srs-section
weight: 15
source: "report3-software-requirement-specification.docx"
---

# II. Software Requirement Specification

## 1. Product Overview

SmartDroneInspection coordinates inspections of buildings. Customers register buildings, request a single visit or a recurring service and agree on the scope and price with a Manager. The Manager records the signed agreement and assigns an Inspector. The Inspector collects evidence, confirms findings and submits a report. An independent Manager reviews the report. The Customer can then read the published report, request clarification or accept the work and pay.

![System Context Diagram](assets/diagrams/context-service.png)

*Figure 1.1 — System context and exchanges with users and external services.*

The web application serves Admin, Manager, Customer and Inspector accounts. Customers can also use the mobile application. A prospective Inspector submits an application before receiving an account. The arrows show the information each participant provides or receives.

**Inspection scope.** Customers can request inspections of office towers, residential buildings, commercial premises, industrial buildings, hotels, hospitals, public buildings and rooftop structures. An inspection covers the building elements listed in the agreed scope, such as façades, balconies, roof coverings and rooftop fixtures.

**Field responsibilities.** The Inspector provides the flight permit and records the field session. SmartDroneHub can supply flight data and mission video. The Inspector remains responsible for aircraft operation and obtaining the necessary clearances. Recording a permit does not grant permission to fly.

**Review and follow-up.** AI services suggest defects and draft text. DroneKnowledgeAI retrieves relevant engineering standards and comparable cases. The Inspector confirms findings and remains responsible for the submitted report. The Customer arranges repairs separately and may request a re-inspection to check the original findings.
