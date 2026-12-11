---
title: "SDD Standard: IEEE Std 1016 Software Design Descriptions"
weight: 20
---

# SDD Standard: IEEE Std 1016 Software Design Descriptions

Applies to **Report 4 — Software Design Document (`reports/report-4-software-design-document/`)**.

---

## 1. Authoritative Basis

- **IEEE Std 1016** (*IEEE Standard for Information Technology — Systems Design — Software Design Descriptions*): Defines the information content, conceptual model, and viewpoint-based organization of a Software Design Description (SDD).

---

## 2. Core Information Model in IEEE Std 1016

IEEE Std 1016 replaces monolithic, unorganized code descriptions with four foundational concepts:

1. **Stakeholder:** Technical readers who use the design—software architects, developers, maintainers, testers, and technical review council members.
2. **Design Concern:** A specific architectural or engineering question (such as modularity, data integrity, authorization isolation, runtime interaction, or deployment scalability).
3. **Design Viewpoint:** A defined convention (notation, diagram type, and rules) chosen specifically to answer a set of design concerns.
4. **Design View:** The concrete representation (diagram + concise explanation + element relationships + design rationale) produced for that viewpoint in the SDD.

---

## 3. Applying IEEE Std 1016 to Report 4 (`Steady-State As-Built` Design)

Report 4 must describe **how the current system is structured and why**, not trace every historical migration step or copy source files line by line.

### 3.1 Viewpoint Mapping in Report 4

| Report 4 Section | IEEE 1016 Viewpoint / Focus | What Belongs Here |
| --- | --- | --- |
| **1. System Design** (`01-system-design.md`) | **Context, Composition & Dependency Viewpoints** | High-level system architecture, Spring Modulith package boundaries, Web/Mobile portal separation, external AI/payment integration boundaries, and package responsibilities. |
| **2. Database Design** (`02-database-design.md`) | **Information Viewpoint** | Current normalized database overview, Entity-Relationship Diagram (ERD), core tables with primary/foreign keys, unique/integrity constraints, and high-level object storage separation (permits, evidence, immutable reports). |
| **3. Detailed Design (`FE-01`–`FE-24`)** (`03-detailed-design.md`) | **Interface, Structure & Interaction Viewpoints** | Per-feature Class Diagram, sequences for the main interactions and relevant alternate paths, primary domain components, design rules, and test references. |

---

## 4. Preventing Bloat, Migration Diaries, and Code Dumps

- **SDD-01 MUST** present **steady-state current design (`as-built`)** in Database Design and Detailed Design. Never narrate change history inside architectural prose (do not write *"added in Flyway V60, modified in V61, backfilled in V64, indexed in V65"*).
- **SDD-02 MUST NOT** dump repetitive boilerplate fields (getters/setters, trivial audit timestamps on every DTO, exhaustive raw enum error catalogs, or low-level MinIO object-key string concatenation templates) unless an invariant depends directly on that structure.
- **SDD-03 MUST** explain **design rationale and invariants** (*why* separation of duties, baseline confirmation locks, idempotent callbacks, or async processing boundaries exist) using diagram guards, notes, or concise prose beside the relevant view.
- **SDD-04 MUST** keep the automated export structure enforced by `test_report4_and_5doc.py` intact (`1. System Design`, `2. Database Design`, `3. Detailed Design` with 24 feature subsections, each containing a Class Diagram, an interaction view, and relevant design rules). Alternate paths can appear in the main sequence or as separate interaction views. The Report 5 workbook provides verification traceability by feature ID.
- **SDD-05 MUST** enforce **Diagram, DBML, and Present-State Parity (`STD-10`)**: whenever a schema column, service class, workflow gate, or role changes, update editable sources (`diagrams/*.drawio`, `diagrams/smartdrone-physical-erd.dbml`, Mermaid specs) and re-export all affected `.png` assets in the same update; delete dropped fields and discontinued workflows from diagrams and prose cleanly instead of keeping before-after contrasts (*"without waiting for..."*, *"formerly..."*, *"in the old flow..."*).
- **SDD-06 MUST** store every new or supplemental system architecture, container, security, activity, state, class, or sequence diagram as a new `<diagram>` tab inside the owning `diagrams/*.drawio` file matching the exact format, XML primitives, stroke weights, typography, and monochrome/native styling of existing tabs in that file (e.g., `sdi-seq-fe18` monochrome `#FFFFFF`/`#000000` `Helvetica` UML conventions for `FE-01`–`FE-24` sequences; native container/card styling in `smartdrone-architecture-diagram.drawio`). Never embed off-style Mermaid-purple fallback renders in `report-4/assets/diagrams/`.
- **SDD-07 MUST** keep every connector and edge label clear of boxes, lifelines, frames, and node labels (`>= 16px` peer clearance, `>= 220px` between sequence lifelines, explicit `<Array as="points">` waypoints when routing past intermediate shapes), verified with `drawio.mjs check`, geometry intersection checks, and visual PNG inspection.
- **SDD-08 MUST** generate `reports/report-4-software-design-document/assets/diagrams/smartdrone-physical-erd-compact.png` and `diagrams/smartdrone-physical-erd-compact.pdf` exclusively from `diagrams/smartdrone-physical-erd.dbml` on **`dbdiagram.io`** (`https://dbdiagram.io`) with **Arrange -> Compact** selected before exporting PNG/PDF; never substitute custom HTML/CSS card grids or fallback renderers without authentic relationship connectors.
