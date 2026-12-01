<div align="center">

# 🏥 Hospital Copilot (`HackCure`)

**Privacy-Preserving AI Inpatient Supervision Platform with Real-Time 3D Digital Twin, Edge Computer Vision, Deterministic Clinical Decision Support (SADM), and HL7 FHIR R4 Interoperability**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?logo=fastapi&logoColor=white)
![SQLModel](https://img.shields.io/badge/SQLModel-SQLite%20%7C%20SQL%20Server-003B57?logo=sqlite&logoColor=white)
![Three.js](https://img.shields.io/badge/3D%20Digital%20Twin-Three.js%20r128-000000?logo=threedotjs&logoColor=white)
![YOLOv8](https://img.shields.io/badge/Vision-YOLOv8n%20%2B%20ByteTrack%20%2B%20DINOv2-FF6F00?logo=pytorch&logoColor=white)
![MQTT](https://img.shields.io/badge/IoT%20Transport-MQTT%20%7C%20HTTP%20HMAC--SHA256-660066?logo=eclipse-mosquitto&logoColor=white)
![HL7 FHIR](https://img.shields.io/badge/Interoperability-HL7%20FHIR%20R4-E11D48)
![Anthropic](https://img.shields.io/badge/AI%20Reasoning-Anthropic%20Claude%20%7C%20n8n%20%7C%20Mock-191919)

</div>

**Hospital Copilot** (`HackCure`) is a multi-layer clinical supervision and hospital operations platform designed for inpatient wards. It combines an on-premise **Raspberry Pi 5 edge perception node** (YOLOv8n + ByteTrack + optional DINOv2 Vision Transformer, thermal imaging, and environmental sensors), a **real-time Three.js 3D digital twin**, **13 event-driven clinical/operational software agents**, **deterministic clinical scoring engines** (NEWS2, qSOFA, SpO2, fever pathways, live diagnostics, psychological screening, and multi-condition crisis prediction), **role-based access control with Privacy-by-Design outbound pseudonymization and AES-256-GCM encryption at rest**, **HMAC-SHA256 IoT frame integrity**, **Clinical Decision Support (SADM)** explainability, and a **read-only HL7 FHIR R4 API**.

---

## 📑 Table of Contents

- [1. Project Introduction](#1-project-introduction)
- [2. Project Context](#2-project-context)
- [3. Actors and Stakeholders](#3-actors-and-stakeholders)
- [4. Functional Modules](#4-functional-modules)
- [5. Business Rules and System Constraints](#5-business-rules-and-system-constraints)
- [6. System Architecture](#6-system-architecture)
  - [6.1 Architectural Overview](#61-architectural-overview)
  - [6.2 Frontend Architecture](#62-frontend-architecture)
  - [6.3 Backend Architecture](#63-backend-architecture)
  - [6.4 Database Architecture](#64-database-architecture)
  - [6.5 External Integrations](#65-external-integrations)
  - [6.6 Data Flow](#66-data-flow)
  - [6.7 Architecture Diagram](#67-architecture-diagram)
- [7. Domain Model](#7-domain-model)
  - [7.1 Entity Catalog](#71-entity-catalog)
  - [7.2 Entity Relationship Diagram](#72-entity-relationship-diagram)
  - [7.3 Key Relationships and Business Significance](#73-key-relationships-and-business-significance)
- [8. Project Structure](#8-project-structure)
- [9. Technologies and Tools](#9-technologies-and-tools)
- [10. Development Work Plan and Roadmap](#10-development-work-plan-and-roadmap)
- [11. Documentation](#11-documentation)
- [12. Installation and Execution](#12-installation-and-execution)
- [13. Contribution Guidelines](#13-contribution-guidelines)
- [14. Project Information](#14-project-information)

---

## 1. Project Introduction

### Overview
**Hospital Copilot (`HackCure`)** is an integrated smart-ward supervision platform covering four inpatient rooms (`101`–`104`) across a multi-floor 3D digital twin. Room `101` supports physical edge instrumentation via a Raspberry Pi 5 running local computer vision and sensor pipelines, while Rooms `102`–`104` (and `101` when no real edge node is active) can be driven by an embedded or standalone physiological and behavioral simulator (`32` YAML scenarios + VitalDB replay).

### Problem Addressed
Inpatient wards—especially during night shifts—face delayed detection of patient falls, unaccompanied bed exits, respiratory or septic deterioration, missed medication administrations, equipment faults, and fragmented clinical workflows across nursing, medical, pharmacy, and pre-hospital teams. Conventional video monitoring compromises patient privacy when raw footage leaves the room, while naive AI alerts suffer from hallucination risks, lack explainability, and fail silently when external cloud services disconnect.

### Proposed Solution
Hospital Copilot separates **safety-critical deterministic detection** from **LLM-assisted clinical synthesis**:
1. **Edge-First Privacy**: Video frames are processed locally on the edge node (`edge/`). Only structured telemetry contracts (`contracts/schemas/*.json`)—never raw video frames—leave the room (with an optional local Gaussian-blurred MJPEG preview).
2. **Deterministic Clinical & Safety Rules**: Fall confirmation, NEWS2 (`Royal College of Physicians 2017`), qSOFA, COPD-adjusted SpO2 thresholds, fever vs. ambient thermal discomfort discrimination, drug-allergy checks, and risk severity classification are computed deterministically in Python.
3. **Human-in-the-Loop AI & SADM**: Generative AI (Anthropic Claude via n8n webhooks or direct local fallback) is strictly confined to drafting explanations, action plans, medical summaries, and shift handovers over **outbound-pseudonymized** payloads (`PAT-0001`). Every recommendation exposes a deterministic confidence score, clinical triggers, and explicit clinician `Validate / Reject` auditability (`api/sadm.py`).
4. **Unified Real-Time Operations**: A Three.js 3D hospital digital twin overlays live patient states, staff interventions, room equipment controls, 21 role-gated operational views, and live ambulance dispatch tracking.

### Main Objectives & Key Features
- **Continuous Multimodal Ward Supervision**: Real-time posture/activity/zone tracking, facial pain/expression analysis, non-contact MLX90640 thermal monitoring, room environment sensing, and 9 medical device types per room.
- **Closed-Loop Risk Lifecycle**: Automatic risk creation, deduplication, multi-channel notification (in-app WebSocket + Telegram), caregiver acknowledgment (`Je prends en charge`), simulated or real staff intervention tracking, and post-exit deterministic verification (`FollowUpAgent`).
- **Clinical Care Suite**: 5–15 year synthetic/live Medical Dossier, 5-stage Fever Pathway, Live Diagnostic Hypotheses, Doctor–Nurse Care Thread, Inpatient Treatment Orders & Medication Administration Plan (`MedicationDose`), Discharge Prescriptions, Pharmacy Inventory, Psychological Screening & Monitoring, Multi-Condition Crisis Prediction, and Ambulance Dispatch with GPS tracking.
- **Security, Compliance & Interoperability (V3)**: JWT HttpOnly RBAC (7 roles), AES-256-GCM field-level encryption at rest, outbound pseudonymization (`IdentityGuard` + log filter), HMAC-SHA256 IoT anti-replay frame verification, TLS 1.3 launcher, IP-stamped `AuditLog`, and read-only HL7 FHIR R4 endpoints.

### Added Value
Hospital Copilot provides an end-to-end reference architecture for trustworthy hospital AI: **graceful degradation at every boundary** (offline edge safety rules + JSONL spooling, MQTT-to-HTTP fallback, n8n-to-local LLM fallback, Anthropic-to-deterministic-mock fallback, VitalDB-to-synthetic fallback) combined with verifiable clinical governance.

---

## 2. Project Context

### Background & Motivation
Modern hospital wards generate heterogeneous data streams—bedside monitors, infusion pumps, nurse call buttons, ambient sensors, EHR notes, and camera feeds—that rarely converge into a single actionable view. Meanwhile, deploying AI in healthcare introduces strict regulatory and operational demands: patient identity protection, non-repudiation of clinical decisions, resilience against network/broker outages, and zero tolerance for unverified diagnostic claims.

### Target Environment & Intended Users
- **Target Environment**: Hospital inpatient ward (4 rooms `101`–`104` across North and South wings, plus first-floor pharmacy, equipment depot, and reception/ambulance bay in the 3D twin), featuring one edge-instrumented room (`101` on Raspberry Pi 5 + CSI/USB camera + MLX90640 thermal array + DHT22 + GPIO actuators) and three virtual/simulated rooms (`102`–`104`).
- **Intended Users**: Ward nurses, duty doctors, general practitioners, psychiatrists/clinical psychologists, hospital pharmacists, ward receptionists, clinic administrators/owners, and ambulance crews/patients (via tokenized mobile/tablet pages).

### Main Use Cases
1. **Night-Shift Fall & Bed-Exit Prevention**: Edge camera + `LocalRules` trigger local buzzer/nightlight immediately offline while `VisionAgent` → `RiskAgent` → `FollowUpAgent` coordinate nurse response and verify recovery.
2. **Early Physiological Deterioration & Sepsis Triage**: `VitalsAgent` computes NEWS2 and 10-minute trends; `FeverAgent` distinguishes true fever from room overheating and drives a 5-stage clinical + lab workup; `PredictionAgent` scores 5 acute crisis risks.
3. **Inpatient Medication Safety**: Doctors author inpatient `TreatmentOrder`s or discharge `Prescription`s with automated allergy/interaction alerts; nurses execute timestamped `MedicationDose` administrations with automated 30-min relaunch and 60-min escalation.
4. **Pre-Hospital Ambulance Coordination**: Reception/doctors dispatch `AmbulanceMission`s, track live GPS or simulated ambulance routes on a Leaflet map & 3D arrival scene, and auto-admit arriving patients into reserved rooms.
5. **Interoperable & Pseudonymized Clinical Exchange**: External systems query patient summaries in HL7 FHIR R4 (`GET /fhir/Patient/{id}/$everything`) with LOINC/UCUM/SNOMED codes while non-clinical roles and outbound AI calls see only pseudonyms (`PAT-0001`).

### Functional Scope
- **Implemented in Repository**: Full FastAPI backend (`29` API/FHIR/Print routers + `/ws` + `/health`), `37` SQLModel tables, `13` asyncio agents, `7` deterministic clinical modules, `12` JSON Schema contracts + HMAC-SHA256 integrity primitives, Raspberry Pi 5 edge pipeline (`edge/`), YOLOv8n + DINOv2 ViT training/inference codebase (`computer_vision/`), 32-scenario simulator (`simulator/`), Three.js 3D twin + 21 frontend views (`dashboard/static/`), Docker/Compose deployment (`Dockerfile`, `docker-compose.yml`), V3 key/certificate/Docker scripts (`scripts/`), `15` n8n workflow definitions (`n8n/`), V3 security/integrity/bias documentation (`docs/`), MIT [`LICENSE`](LICENSE), and `32` test files across all subpackages.
- **User-Supplied / Excluded from Git**: Trained model binary weights (`*.pt`, `*.pth`, `edge/models/ferplus.onnx`) are excluded via `.gitignore`; when absent, `edge/` automatically falls back to pre-trained pose or synthetic simulation mode.

### Technical Challenges Addressed
- **Zero Raw Video Transmission**: Running YOLOv8n + ByteTrack + optional DINOv2 + FER+ directly on constrained edge hardware (`Raspberry Pi 5`) with automatic fallback (`trained weights → pose model → synthetic`).
- **SQLite Async Concurrency**: Preventing database lock contention between 13 concurrent `asyncio` agents and FastAPI handlers via WAL mode, subsampled telemetry writes, and strict avoidance of `await` calls inside SQLite write transactions.
- **Outbound Privacy Guarantee**: Enforcing pseudonymization at the network boundary (`privacy.outbound`, `IdentityGuard`, `LogFilter`, WebSocket role filtering) rather than relying on individual callers.

---

## 3. Actors and Stakeholders

Authentication (`dashboard/app/auth.py`) enforces **7 RBAC roles** via HS256 JWT (`hackcure_token` HttpOnly cookie or `Authorization: Bearer`), alongside tokenized patient/ambulance endpoints and system actors.

| Actor | Description | Main Responsibilities | Permissions |
|---|---|---|---|
| **Nurse** (`nurse`) | Frontline ward nursing staff | Monitor 3D twin & vitals, acknowledge/resolve risks, administer scheduled/PRN medications, update fever exam checklists, post in doctor–nurse care thread, manage room equipment & ambulances | `view_twin`, `control_equipment`, `view_pharmacy`, `view_clinical`, `view_command`, `manage_risks`, `view_patients`, `edit_patients`, `view_shift_report`, `edit_shift_report`, `view_medical_docs`, `view_history`, `view_identity`, `view_medical_record`, `open_medical_record`, `view_diagnostics`, `post_care_message`, `view_treatment_orders`, `view_care_plan`, `administer_medication`, `view_psychology`, `view_predictions`, `view_ambulances`, `manage_ambulances`, `run_demo` |
| **Duty Doctor** (`duty_doctor`) | On-call physician handling acute escalations | Triage high/critical alerts, decide diagnostic hypotheses, validate fever lab workups, sign inpatient treatment orders, write/sign medical reports & discharge prescriptions, validate SADM recommendations | All Nurse permissions **plus** `create_patients`, `edit_pharmacy`, `write_medical_docs`, `write_medical_record`, `decide_diagnostics`, `write_treatment_orders`, `view_psych_answers` |
| **General Doctor** (`general_doctor`) | Attending ward physician | Manage patient admissions/discharges, longitudinal medical dossier, diagnostic hypotheses, inpatient/discharge prescribing, clinical summaries | Same full clinical & prescribing permissions as `duty_doctor` |
| **Psychiatrist** (`psychiatrist`) | Psychiatrist / clinical psychologist | Review psychological questionnaires (`answers_json`, `q9_positive`), interpret wellbeing scores, author psychotherapeutic prescriptions, document clinical/medical dossier notes | `view_twin`, `view_pharmacy`, `view_clinical`, `view_command`, `view_patients`, `view_shift_report`, `view_medical_docs`, `view_history`, `view_identity`, `view_medical_record`, `write_medical_record`, `open_medical_record`, `view_diagnostics`, `post_care_message`, `view_treatment_orders`, `view_care_plan`, `view_psychology`, `view_psych_answers`, `write_psychology`, `view_predictions`, `view_ambulances`, `run_demo` |
| **Pharmacist** (`pharmacist`) | Hospital pharmacist (privacy-restricted identity view) | Manage medication stock/expiry alerts, dispense/stop treatments, review inpatient treatment orders and patient allergies (sees pseudonym `PAT-xxxx` via `IdentityGuard`) | `view_twin`, `view_pharmacy`, `edit_pharmacy`, `open_medical_record`, `view_record_pharmacy`, `view_treatment_orders`, `run_demo` |
| **Receptionist** (`receptionist`) | Ward admission & dispatch desk | Register/admit/discharge patients, manage ambulance missions & room reservations, view ward occupancy without accessing clinical diagnosis/labs | `view_twin`, `view_pharmacy`, `view_clinical`, `view_command`, `view_patients`, `edit_patients`, `create_patients`, `view_shift_report`, `view_medical_docs`, `view_history`, `view_identity`, `view_record_identity`, `open_medical_record`, `view_ambulances`, `manage_ambulances`, `run_demo` |
| **Owner** (`owner`) | Clinic administrator / system owner | Full clinical, administrative, and user-management authority (`manage_users`); also acts as identity for `PLATFORM_SERVICE_TOKEN` (`n8n-service`) | All `29` permissions in `PERMISSIONS` (including `manage_users` and `write_psychology`) |
| **Patient** *(Tokenized)* | Inpatient or transported patient | Complete tablet psychological admission questionnaire (`/patient/questionnaire/{token}`) | Public token-scoped `GET`/`POST /api/psych/questionnaire/{token}` only |
| **Ambulance Crew** *(Tokenized)* | Pre-hospital EMS crew | Transmit live smartphone GPS coordinates during transport (`/ambulance/track/{token}`) | Public token-scoped `GET`/`POST /api/ambulances/track/{token}` only |
| **Edge Node / Simulator** | Automated IoT & simulation producers | Stream signed/contracted telemetry (`vision/*`, `thermal`, `env`, `call`, `device/*`, `safety/alarm`, `cmd/ack`) and execute room actuator commands | MQTT topics or `POST /api/ingest` (`EDGE_HMAC_KEY` verified when configured) |

### Use-Case Interactions

```mermaid
flowchart LR
    subgraph Clinical["Clinical Staff"]
        Nurse["Nurse"]
        Doctor["Duty / General Doctor"]
        Psych["Psychiatrist"]
    end

    subgraph Ops["Admin & Support"]
        Pharm["Pharmacist"]
        Recep["Receptionist"]
        Owner["Owner"]
    end

    subgraph External["External & Field"]
        Patient["Patient (Tablet)"]
        EMS["Ambulance Crew (GPS)"]
        Edge["Edge Pi 5 / Simulator"]
    end

    subgraph System["Hospital Copilot Platform"]
        UC1(("3D Twin & Telemetry"))
        UC2(("Risk Triage & Follow-Up"))
        UC3(("SADM Validate / Reject"))
        UC4(("Fever & Diagnostics"))
        UC5(("Orders & Care Plan"))
        UC6(("Pharmacy & Allergies"))
        UC7(("Psych Screening"))
        UC8(("Admissions & Ambulances"))
        UC9(("EHR & HL7 FHIR R4"))
        UC10(("User Management"))
    end

    Nurse --> UC1 & UC2 & UC3 & UC5 & UC8
    Doctor --> UC1 & UC2 & UC3 & UC4 & UC5 & UC6 & UC9
    Psych --> UC1 & UC3 & UC7 & UC9
    Pharm --> UC6 & UC9
    Recep --> UC8 & UC9
    Owner --> UC10 & UC1 & UC3 & UC9
    Patient --> UC7
    EMS --> UC8
    Edge --> UC1 & UC2
```

---

## 4. Functional Modules

| Module | Directory / Files | Description | Main Functionalities | Dependencies |
|---|---|---|---|---|
| **Edge Perception & Safety** | `edge/` (`main.py`, `vision/`, `thermal/`, `sensors/`, `actuators/`, `safety/`, `transport/`) | Raspberry Pi 5 room node (`101`) with offline resilience | YOLOv8n/pose/fake pipeline, bed/door/exit zone hysteresis, FER+ expression, MLX90640 thermal & DHT22/GPIO sensors, local fall/call/nightlight/climate rules, offline JSONL queue, blurred MJPEG stream | `computer_vision/src`, `contracts/`, OpenCV, Ultralytics, PyYAML, `paho-mqtt` |
| **Computer Vision Training & Analytics** | `computer_vision/` (`src/`, `scripts/`, `configs/`, `tests/`) | Offline dataset curation, model training, temporal & ViT analysis | Dataset audit/harmonization (TCC-Person-Fall, Human Fall v2, GMDCSA-24), YOLOv8n + ByteTrack tracking, multi-frame fall detector, DINOv2 ViT-S/14 + attention pooling classifier, `TemporalRiskAnalyzer`, ONNX/TorchScript export | Ultralytics, PyTorch, Torchvision, OpenCV, Pandas |
| **Contracts & Ingestion** | `contracts/`, `dashboard/app/contracts.py`, `dashboard/app/ingest/` | Unified MQTT/HTTP/Simulator ingestion and schema/integrity gate | Validates `12` JSON Schemas (`vision_*`, `thermal`, `env`, `call`, `device`, `safety_alarm`, `cmd*`, `sim_scenario`), enforces HMAC-SHA256 `seq`/`ts`/`sig`, updates `room_state`, persists subsampled readings, publishes to `EventBus`, coalesces `/ws` at 2 Hz | `jsonschema`, `aiomqtt`, `contracts/integrity.py`, SQLModel |
| **Multi-Agent Supervision** | `dashboard/app/agents/` (`13` agents + `base.py`, `specs.py`, `plans.py`, `llm.py`) | Asynchronous `EventBus`-driven clinical & operational agents | `VisionAgent`, `VitalsAgent`, `EnvironmentAgent`, `RiskAgent`, `FollowUpAgent`, `ReportAgent`, `FeverAgent`, `DiagnosticsAgent`, `MedicationAgent`, `InterventionAgent`, `PsychAgent`, `PredictionAgent`, `AmbulanceAgent` | `EventBus`, `clinical/`, `orchestration.py`, `notify/` |
| **Deterministic Clinical Engines** | `dashboard/app/clinical/` (`news2.py`, `spo2.py`, `fever.py`, `labs.py`, `diagnostics.py`, `psych.py`, `prediction.py`) | Pure deterministic clinical rules and scoring algorithms | NEWS2 (scales 1 & 2 COPD), qSOFA, COPD-aware SpO2 classification, true fever vs. thermal rise, lab panel suggestion & simulation, weighted diagnostic hypotheses & drug interactions, PHQ/GAD/ISI-like psych scoring, 5-crisis risk prediction | Standard Python + room telemetry + patient profile |
| **Orchestration & Notifications** | `dashboard/app/orchestration.py`, `n8n.py`, `notify/telegram.py` | Hybrid n8n + Claude LLM reasoning with automatic local fallback | Probes n8n `/healthz`, posts pseudonymized webhook payloads (`11` workflows in `specs.py`), executes local Anthropic Claude or `MockLlm` fallback if n8n is unreachable, sends Telegram HTML alerts | `httpx`, `anthropic`, `privacy.py` |
| **Hospital Care & EHR Workflows** | `dashboard/app/api/`, `care.py`, `medical_history.py`, `resolutions.py`, `ambulance.py`, `equipment.py` | End-to-end clinical operations, pharmacy, dossier, and EMS | Patient CRUD & admissions, 5–15 yr medical dossier, fever pathway, live diagnostics + care chat, `TreatmentOrder` + `MedicationDose` MAR, discharge prescriptions, pharmacy stock/allergy checks, psych questionnaires, ambulance GPS/sim dispatch, printable HTML/PDF-ready templates | SQLModel, Jinja2, `auth.py`, `audit.py` |
| **V3 Governance, Privacy & FHIR** | `dashboard/app/privacy.py`, `crypto.py`, `audit.py`, `api/sadm.py`, `api/fhir.py`, `serve.py` | Privacy-by-Design, SADM explainability, encryption, and interoperability | Outbound pseudonymization (`IdentityGuard`, `LogFilter`, WS scrubbing), AES-256-GCM `EncryptedStr`, SADM confidence + `Validate/Reject`, read-only HL7 FHIR R4 (`/fhir/*`), IP-stamped `AuditLog`, TLS 1.3 launcher | `cryptography`, `PyJWT`, `bcrypt`, SQLAlchemy |
| **3D Digital Twin & Web UI** | `dashboard/static/` (`index.html`, `js/`, `css/`, `templates/print/`) | Interactive 2-floor hospital 3D visualization and 21 operational views | Three.js r128 scene (`101`–`104`, floor 1 pharmacy/equipment), animated patient & staff avatars, CCTV mode, Chart.js vitals charts, Leaflet ambulance map, SADM/FHIR/integrity overlays | Three.js r128, Chart.js 4.4.1, Leaflet 1.9.4, WebSocket `/ws` |
| **Ward & Clinical Simulator** | `simulator/` (`engine.py`, `sim.py`, `vitaldb_replay.py`, `scenarios/`) | Embedded and standalone physiological + behavioral simulator | Simulates 4 rooms, 9 device types/room, `32` YAML crisis & `*_resolves` caregiver intervention scenarios, VitalDB real-case replay with synthetic fallback, optional HMAC frame signing | PyYAML, `requests`, `paho-mqtt`, optional `vitaldb` |

### Detailed Agent Breakdown (13 Active Agents)
1. **`VisionAgent`**: Smooths vision states via hysteresis, detects falls, patient calls, pain expressions, unaccompanied night bed exits, prolonged toilet visits (`> threshold`), out-of-room exits, behavioral risks, and local edge alarms; emits `MoodObservation` and `internal/risk_candidate`.
2. **`VitalsAgent`**: Monitors 9 device types against patient-adjusted limits (e.g., COPD SpO2 scale), computes 10-minute physiological slopes, deterministic NEWS2, sepsis trends, IV empty/occlusion, transfusion reactions, and `equipment_fault` aggregation.
3. **`EnvironmentAgent`**: Regulates room thermal comfort (`> 27 °C` AC on, `< 19 °C` heater on, closes windows when HVAC runs, returns to idle between `21–25 °C`) via `cmd/*` + `cmd/ack`, respecting edge manual/local rule freezes.
4. **`RiskAgent`**: Consumes `internal/risk_candidate` and `internal/risk_clear`; computes deterministic severity (`severity_for`), deduplicates open risks per `(room_code, type)`, broadcasts immediately over `/ws`, dispatches to n8n `risk-triage` or local LLM for 3–6 step `ActionPlan`s, and triggers notifications.
5. **`FollowUpAgent`**: Tracks `StaffVisit` lifecycle on staff entry/exit; waits `FOLLOWUP_RECHECK_S` after exit and deterministically verifies recovery (`verify_risk`) before marking `resolved` or escalating persistent risks to `escalated` + notifying duty doctor.
6. **`ReportAgent`**: Generates structured shift handover reports (`ShiftReport`), draft physician medical reports (`MedicalReport`), and medical dossier summaries (`record-summary`).
7. **`FeverAgent`**: Distinguishes true core fever (`≥ 38.0 °C` or repeated `≥ 37.8 °C` with ambient thermal check) from room overheating; manages the 5-stage `FeverPathway`, proposes deterministic lab panels (`labs.py`), and simulates delayed lab results (`FEVER_LAB_DELAY_S`).
8. **`DiagnosticsAgent`**: Recomputes live `DiagnosticHypothesis` rankings (`diagnostics.py`) every `DIAGNOSTICS_TICK_S` (`10 s`), manages the doctor–nurse `CareMessage` thread, and invokes `diagnostics-live` synthesis.
9. **`MedicationAgent`**: Evaluates scheduled & PRN `MedicationDose` administrations on `TreatmentOrder`s; sends due reminders, 30-min overdue relaunches (`MED_RELAUNCH_S`), and 60-min doctor escalations (`MED_ESCALATE_S`).
10. **`InterventionAgent`**: Automatically drafts clinical intervention notes (`MedicalRecordEntry` of type `intervention`) when a `StaffVisit` ends and a risk resolves.
11. **`PsychAgent`**: Processes tokenized tablet admission questionnaires (`PsychQuestionnaire`), computes continuous wellbeing scores (`0–100`) every `PSYCH_TICK_S` (`20 s`) from questionnaire + facial expressions + sleep + behavior, and raises `psych_alert` (`critical`) on positive suicide-screening item Q9 (`q9_positive`) or `psych_low_wellbeing` below `PSYCH_THRESHOLD` (`50`).
12. **`PredictionAgent`**: Runs every `PREDICTION_TICK_S` (`10 s`) to score 5 conditions (`seizure`, `sepsis`, `cardiac`, `deterioration`, `diabetes`) with estimated time windows and opens `predicted_*` risks when scores cross intervention thresholds (`≥ 60` / `≥ 80` critical).
13. **`AmbulanceAgent`**: Advances simulated or GPS-tracked `AmbulanceMission`s, updates ETA/distance, notifies arrival (`AMBULANCE_ARRIVAL_M = 60 m`), coordinates 3D room installation, and generates arrival briefings.

---

## 5. Business Rules and System Constraints

### Authentication and Authorization
- **JWT Cookie & Bearer Auth**: `POST /api/auth/login` verifies bcrypt hashes (`passlib`/`bcrypt`) and issues an HS256 JWT in HttpOnly cookie `hackcure_token` (12h default expiry via `JWT_EXPIRE_MINUTES=720`), also accepted via `Authorization: Bearer <token>`.
- **Service Account**: `PLATFORM_SERVICE_TOKEN` grants `owner`-level permissions as `n8n-service` so external n8n workflows can update plans, escalate risks, and deliver LLM results.
- **RBAC Enforcement**: Every sensitive FastAPI endpoint enforces `auth.require(...)` dependencies against `PERMISSIONS` (`29` granular capabilities). `AUTH_REQUIRED=0` falls back to demo `owner` mode for isolated testing.

### User and Actor Management
- **Seeded Demo Accounts**: `seed.py` creates 7 idempotent role accounts (`pharmacien`, `receptionniste`, `infirmier`, `medecin_garde`, `medecin`, `owner`, `psychiatre`) sharing `DEMO_PASSWORD` (`hackcure2026` by default).
- **Admin Isolation**: Only `owner` (`manage_users`) can list, create, modify, or deactivate user accounts (`api/users.py`).

### Data Validation
- **Contract Validation**: All incoming telemetry via MQTT or `POST /api/ingest` must match one of `12` JSON Schemas (`contracts/schemas/*.json`) via `contracts.validate()`; invalid payloads return HTTP `422` (or are dropped/counted in MQTT).
- **LLM Output Validation**: `agents/specs.py` enforces strict JSON extraction (`extract_json`) and required-key checks (`validate(workflow, data)`), automatically falling back to deterministic mock outputs on schema mismatch or timeout.

### Workflow and Lifecycle Rules
- **Risk Deduplication & Lifecycle**: Open risks (`open`, `in_progress`, `escalated`) are deduplicated per `(room_code, type)`—repeated signals append timestamped notes and may upgrade severity rather than creating duplicate tickets.
- **No Silent Auto-Clear of Clinical Risks**: `AUTO_CLEARABLE` is restricted strictly to `thermal_discomfort` and `room_overheat`. Clinical risks can only resolve through caregiver intervention and deterministic `FollowUpAgent` verification (`verify_risk`).
- **Fever Pathway Progression**: `clinical_exam → lab_proposed → lab_ordered → lab_results → resolved`.
- **Treatment Order & MAR Generation**: Signing a `TreatmentOrder` transitions `draft → active` and generates timestamped `MedicationDose` rows; stopping transitions to `stopped` and cancels pending doses.
- **SADM Governance**: SADM confidence scores (`20–97%`) and clinical triggers are purely consultative (`"Recommandation consultative — la décision et la signature restent celles du médecin"`). Only clinical staff (`nurse`, `duty_doctor`, `general_doctor`, `psychiatrist`, `owner`) can post `validated` or `rejected` decisions (`POST /api/sadm/decisions`), never automated agents.

### Access Restrictions & Privacy by Design (V3)
- **Outbound Pseudonymization (`PSEUDONYMIZE_OUTBOUND=1`)**: `privacy.outbound()` scrubs all patient names (`first_name`, `last_name`, `full_name`) to `PAT-xxxx` and truncates `birth_date` to birth year before any payload reaches Anthropic LLM, n8n webhooks, Telegram, or server logs (`LogFilter`).
- **Role-Based Identity Guard**: `IdentityGuard` ASGI middleware and WebSocket `ConnectionManager.broadcast()` automatically scrub patient identity for authenticated roles lacking `view_identity` (specifically `pharmacist`).
- **Scoped EHR & FHIR Access**: Both `/api/dossier` and `/fhir` enforce three access scopes: `full` (doctors, psychiatrist, owner, nurses), `pharmacy` (pharmacist: pseudonymized `Patient`, `AllergyIntolerance`, `MedicationRequest`), and `identity` (receptionist: `Patient`, `Encounter` without clinical notes).

### Relationships, Dependencies & Medication Safety
- **Single Active Patient Per Room**: `Admission` enforces at most one active (`discharged_at IS NULL`) admission per room in `state.room_to_patient`.
- **Allergy & Interaction Screening**: Creating or checking `PrescriptionLine` or `TreatmentOrderLine` cross-references `Patient.allergy_list` against `Medication.allergen_tags` and checks pairwise drug interactions (`clinical/diagnostics.py`), setting `allergy_warning` / `interaction_alert`.
- **Edge Safety Supremacy**: `edge/safety/local_rules.py` executes autonomously without network connectivity and refuses server commands to switch off `light` or `buzzer` within `60 s` of a fall alarm. Manual commands freeze local climate rules for `10 min` (`2 min` for `EnvironmentAgent`).

### Notifications, Escalations & Data Integrity
- **Alert Routing**: `RiskAgent` creates in-app `Notification`s and dispatches Telegram alerts for `severity >= medium` (nurse) and `>= high` (duty_doctor).
- **Escalation Windows**: Unacknowledged risks escalate after `ESCALATION_CRITICAL_S=120s`, `ESCALATION_HIGH_S=600s`, and `ESCALATION_MEDIUM_S=1800s`.
- **IoT Frame Integrity (`EDGE_HMAC_KEY`)**: When configured (`enforced` mode), `dashboard/app/ingest/integrity.py` rejects frames missing `seq`/`sig` (`unsigned`), failing HMAC-SHA256 over `topic + "\n" + canonical_json(payload)` (`bad_signature`), older than `FRAME_MAX_AGE_S=30s` or ahead by `> FRAME_MAX_FUTURE_S=5s` (`stale`), or with non-increasing `seq` (`replay`, allowing restart recovery only after `> 30s` silence). Server-to-edge `cmd/*` and `sim/scenario` are exempt.
- **Encryption at Rest (`DATA_ENCRYPTION_KEY`)**: `EncryptedStr` (`crypto.py`) encrypts `Patient.first_name`, `Patient.last_name`, `MedicalRecordEntry.content`, and `PsychQuestionnaire.answers_json` using `AES-256-GCM` (`enc:v1:` + 12-byte random nonce + ciphertext + 16-byte tag, AAD `b"hackcure-v1"`). Without the matching key, encrypted fields render safely as `🔒 chiffré`.

### System Constraints & Graceful Fallbacks
- **Edge Bandwidth/Privacy Constraint**: Raw camera frames are never transmitted to the backend; `edge/main.py` supports an optional `320×240` Gaussian-blurred MJPEG preview (`--stream-port`).
- **SQLite Concurrency Constraint**: `db.py` enables `PRAGMA journal_mode=WAL`, `synchronous=NORMAL`, and `foreign_keys=ON`; agents release DB sessions before any `await`.
- **Multi-Layer Fallback Guarantee**:
  - MQTT down → HTTP `POST /api/ingest` + `edge/offline_queue.jsonl`
  - n8n offline → in-process `orchestration._run_local`
  - Anthropic API missing/timeout → deterministic `FALLBACK_PLANS` & `specs.mock()`
  - VitalDB unreachable → `vitaldb_replay.synthetic_track()`
  - Edge YOLO weights missing → `yolo11n-pose.pt`/`yolov8n-pose.pt` → `FakePipeline`

---

## 6. System Architecture

### 6.1 Architectural Overview
Hospital Copilot follows an **event-driven modular monolith** architecture for the central clinical server (`dashboard/`), paired with an **autonomous edge computing node** (`edge/`) and a **decoupled scenario simulator** (`simulator/`).
- **Communication Protocols**: MQTT (Mosquitto) and/or REST batch HTTP (`POST /api/ingest`) for Edge/Simulator → Server ingestion; in-process `asyncio.Queue` `EventBus` for inter-agent pub/sub; WebSocket (`/ws`) for real-time 3D twin updates; HTTP webhooks for n8n orchestration; HTTPS/TLS 1.3 (`serve.py`) for transport security.
- **Separation of Concerns**: Perception (`edge/`, `computer_vision/`) is isolated from clinical state and business rules (`dashboard/app/clinical/`, `agents/`), which are isolated from generative AI phrasing (`orchestration.py`, `llm.py`, `n8n.py`) and UI presentation (`dashboard/static/`).

### 6.2 Frontend Architecture
The web interface (`dashboard/static/index.html`) is built with **framework-free modular JavaScript (IIFE modules)** over **Three.js r128**, **Chart.js 4.4.1**, and **Leaflet 1.9.4**:
- **Persistent 3D Viewport**: `scene.js`, `floors.js`, `avatars.js`, `staff-avatars.js`, `ambulance-3d.js`, and `equipment.js` render a 2-floor hospital clinic (Rooms `101`–`104` on Ground Floor; Pharmacy, Equipment Room, and Consultation/Corridor areas on Floor 1) with OrbitControls, CCTV scanline mode, and live animated avatars.
- **Overlay View Registry (`nav.js`)**: `Views.register()` mounts 21 operational HTML panels (`#view-overlay`) above the live Three.js canvas without resetting the WebGL context (`twin`, `staff`, `pharmacy`, `cameras`, `devices`, `detection`, `command`, `patients`, `shift`, `report`, `prescription`, `history`, `dossier`, `diagnostics`, `treatment`, `careplan`, `psych`, `predictions`, `ambulances`, `agentsmap`, `users`).
- **Real-Time State & V3 Overlays**: `app.js` maintains the `/ws` connection, routing `room_state`, `patient_event`, `agent_log`, `agent_status`, `risk`, `notification`, `staff_visit`, `kpi`, `device_batch`, `cmd_ack`, and `n8n_status`. Additive V3 scripts (`js/v3/sadm.js`, `fhir-export.js`, `frame-integrity.js`) inject confidence/validation widgets, HL7 FHIR JSON downloads, and HMAC frame monitoring.
- **Print Views**: Server-rendered Jinja2 templates (`dashboard/templates/print/`) format prescriptions, medical reports, shift reports, dossier entries, and patient summaries using `css/print.css`.

### 6.3 Backend Architecture
Built on **FastAPI** (`dashboard/app/main.py` with `lifespan` management, invoked via `dashboard/serve.py` or `dashboard/server.py`):
- **Middleware Stack**: `ClientIpMiddleware` (captures `X-Forwarded-For` / peer IP into `contextvars` for `AuditLog`) and `IdentityGuard` (ASGI response scrubber for non-`view_identity` roles).
- **API Layer (`dashboard/app/api/`)**: `29` active FastAPI routers covering authentication, rooms, devices, clinical dossiers, fever pathways, live diagnostics & care plan, pharmacy & prescriptions, risks & SADM, ambulances, psychology, predictions, edge/camera relay, n8n callbacks, integrity stats, and HL7 FHIR R4.
- **Ingestion & Bus (`ingest/`, `bus.py`, `ws.py`)**: `handler.handle()` validates JSON Schemas (`contracts.py`), verifies HMAC-SHA256 (`ingest/integrity.py`), updates `state.room_states`, persists subsampled snapshots/readings, projects legacy 3D `patient_event`s, pushes events to `EventBus`, and coalesces `/ws` broadcasts at `2 Hz`.
- **Agent & Clinical Layer (`agents/`, `clinical/`)**: `agents/manager.py` launches `13` supervised `Agent` asyncio tasks with automatic restart-on-error (`base.py`) and real-time `AgentLog` broadcasting.

### 6.4 Database Architecture
- **ORM & Engines (`db.py`, `models.py`)**: **SQLModel** + **SQLAlchemy** across **37 relational tables**. Defaults to local **SQLite** (`dashboard/clinic.db`) configured with `WAL` journal mode and `foreign_keys=ON`; supports **Microsoft SQL Server** when `DATABASE_URL` (`mssql+pyodbc://...`) is configured.
- **Migrations & Startup Seeding**: `init_db()` runs `SQLModel.metadata.create_all()`, applies additive SQLite column migrations (`_migrate_columns()`), invokes `crypto.migrate()` to encrypt any legacy plaintext sensitive fields if `DATA_ENCRYPTION_KEY` is active, and runs idempotent `seed.seed_all()` (4 patients, 4 rooms, 36 devices, 28 medications, 7 users, 8 staff, and 5–15 years of synthetic medical history).

### 6.5 External Integrations
- **Anthropic Claude API (`anthropic>=0.40`)**: Asynchronous JSON completions (`AnthropicLlm`) using `LLM_MODEL` (`claude-sonnet-5-5` configurable) over outbound-pseudonymized prompts.
- **n8n Workflow Engine (Optional)**: Webhook dispatch (`POST {N8N_BASE_URL}/webhook/{name}` with `X-Hospital-Secret`), `/healthz` polling every `20 s`, and Wait-node resume callbacks (`risk-triage`) authenticated via `PLATFORM_SERVICE_TOKEN`.
- **Eclipse Mosquitto MQTT Broker (Optional)**: Asynchronous `aiomqtt` subscriber (`dashboard/app/ingest/mqtt.py`) and `paho-mqtt` edge/simulator publisher supporting optional TLS (`MQTT_TLS=1`, port `8883`).
- **Telegram Bot API (Optional)**: Asynchronous HTML notifications via `httpx` (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`), filtered by `privacy.outbound("telegram", ...)`.
- **VitalDB (Optional)**: Real anonymized physiological waveforms (`Solar8000/HR`, `PLETH_SPO2`, `ART_SBP`, `ART_DBP`) replayed at `1 Hz` with automatic synthetic fallback.

### 6.6 Data Flow
1. **Capture / Generation**: On Room `101`, `edge/main.py` reads camera frames, MLX90640 thermal array, DHT22, call button, and door contact; it runs `PatientMonitor` (YOLOv8n + ByteTrack + optional DINOv2 + `FallDetector`), maps posture/zone/activity, checks `LocalRules` (driving local GPIO buzzer/nightlight/HVAC immediately), and signs payloads with `EDGE_HMAC_KEY`. Rooms `102`–`104` are driven by `simulator/engine.py`.
2. **Transport & Verification**: Messages arrive via MQTT (`hackcure/room/{room}/...`) or HTTP batch (`POST /api/ingest`), pass `contracts.validate()` (JSON Schema) and `integrity.check()` (HMAC-SHA256, timestamp window, monotonic `seq`).
3. **State & Bus Distribution**: `ingest/handler.py` updates `state.room_states`, writes subsampled readings (`VitalReading`, `EnvironmentReading`, `PatientStateSnapshot`) to SQLite/SQL Server, broadcasts `room_state` at `2 Hz` over `/ws`, and publishes onto `EventBus`.
4. **Deterministic Agent Reasoning**: Subscribed agents (`VisionAgent`, `VitalsAgent`, `FeverAgent`, `PsychAgent`, `PredictionAgent`, etc.) evaluate deterministic clinical rules and publish `internal/risk_candidate`.
5. **Risk Creation & AI Enrichment**: `RiskAgent` assigns deterministic severity, deduplicates, writes `Risk` to DB, broadcasts to `/ws`, notifies via Telegram/in-app, and calls `n8n` (or local `AnthropicLlm` / `MockLlm`) using **pseudonymized** data to populate `ActionPlan` + `ActionStep`s.
6. **Clinician Action & Verification**: Clinicians inspect the SADM confidence breakdown (`GET /api/sadm/explain`), validate/reject recommendations (`POST /api/sadm/decisions` → `AuditLog`), and trigger resolution (`POST /api/risks/{id}/resolve`). `FollowUpAgent` verifies room state recovery after staff visit exit.

### 6.7 Architecture Diagram

```mermaid
flowchart TB
    subgraph Edge["Edge Node — Room 101 (Raspberry Pi 5)"]
        Cam["Camera / Video"] --> CV["YOLOv8n + ByteTrack + DINOv2 (opt.) + FER+"]
        Therm["MLX90640 Thermal + DHT22 + GPIO"] --> EdgeCore["edge/main.py + ZoneTracker + PostureMap"]
        CV --> EdgeCore
        EdgeCore --> LocalRules["LocalRules (Offline Buzzer / Nightlight / HVAC)"]
        EdgeCore --> Signer1["contracts/integrity.py (HMAC-SHA256) + Offline JSONL"]
    end

    subgraph Sim["Simulator (Embedded or Standalone)"]
        YAML["32 YAML Scenarios + VitalDB / Synthetic"] --> SimEng["simulator/engine.py + Signer"]
    end

    subgraph Transport["Ingestion & Messaging"]
        MQTT["Mosquitto MQTT Broker (Optional)"]
        HTTPIng["POST /api/ingest"]
    end

    Signer1 -->|"MQTT or HTTP"| Transport
    SimEng -->|"Direct / MQTT / HTTP"| Transport

    subgraph Backend["FastAPI Backend (dashboard/app/)"]
        Val["contracts.validate() + ingest/integrity.py"]
        Handler["ingest/handler.py + state.room_states"]
        Bus["asyncio EventBus"]
        Agents["13 Asyncio Agents (Vision, Vitals, Risk, FollowUp, Fever, Psych, Prediction, Care, Env, Report, Ambulance)"]
        Clin["Deterministic Clinical Modules (NEWS2, SpO2, Fever, Labs, Diagnostics, Psych, Prediction)"]
        Gov["V3 Governance: Privacy Outbound + IdentityGuard + AES-256-GCM + AuditLog"]
        APIs["29 REST / Print / SADM / HL7 FHIR R4 Routers + /ws (2 Hz)"]
        DB[("SQLite WAL / SQL Server\n37 SQLModel Tables")]

        Val --> Handler --> Bus --> Agents
        Agents <--> Clin
        Agents --> DB
        Handler --> DB
        APIs <--> Gov <--> DB
        Handler --> APIs
    end

    Transport --> Val

    subgraph External["External Services (Optional with Local Fallback)"]
        N8N["n8n Orchestrator (Webhooks + Wait/Resume)"]
        Claude["Anthropic Claude API"]
        TG["Telegram Bot API"]
    end

    Agents <-->|"Pseudonymized JSON"| N8N
    N8N <-->|"Prompts"| Claude
    Agents -->|"Local Fallback"| Claude
    Agents -->|"Pseudonymized Alerts"| TG
    N8N -->|"Alerts"| TG

    subgraph Client["Web Browser (dashboard/static/)"]
        UI["Three.js 3D Digital Twin + 21 Views + Chart.js + Leaflet + SADM/FHIR UI"]
    end

    APIs <-->|"WebSocket /ws + REST + HTTPS TLS 1.3"| UI
```

---

## 7. Domain Model

The persistence layer (`dashboard/app/models.py`) defines **37 SQLModel relational tables**. Fields marked with `EncryptedStr` (`Patient.first_name`, `Patient.last_name`, `MedicalRecordEntry.content`, `PsychQuestionnaire.answers_json`) are transparently encrypted with **AES-256-GCM** when `DATA_ENCRYPTION_KEY` is configured.

### 7.1 Entity Catalog

| Domain Group | Entities (`models.py`) | Purpose & Key Attributes |
|---|---|---|
| **Spatial & Hardware** | `Room`, `RoomEquipment`, `MedicalDevice` | Ward rooms (`101`–`104`, `is_real_instrumented`), room actuators (`window`, `heater`, `ac`, `light`), and 9 medical devices per room (`device_id`, `type`, `status`, `last_seen`). |
| **Patient & Stay** | `Patient`, `Admission` | Patient demographics (`patient_id`, pseudonym `code` e.g. `PAT-0001`, encrypted `first_name`/`last_name`, `birth_date`, `allergies`, `fall_risk`, `history`) and admissions (`room_code`, `admitted_at`, `discharged_at`, `reason`). |
| **Telemetry & Snapshots** | `VitalReading`, `EnvironmentReading`, `PatientStateSnapshot` | Time-series vitals (`hr`, `spo2`, `sys`, `dia`, `map`, `tempC`, `rr`, `glucose`), ambient readings (`tempC`, `humidity`, `skinTempC`), and vision posture/activity/zone snapshots. |
| **Risk & Intervention Loop** | `Risk`, `ActionPlan`, `ActionStep`, `StaffVisit` | Clinical/environmental alerts (`type`, `severity`, `status`, `news2`, `dedup_key`, `handled_by`, `n8n_resume_url`), AI/fallback action plans, checklist steps, and staff room visits. |
| **Access & Staff** | `User`, `Staff` | Authenticated RBAC accounts (`username`, `hashed_password`, `role`) and operational ward staff roster (`on_duty`, `current_room`). |
| **Pharmacy & Prescribing** | `Medication`, `Treatment`, `Prescription`, `PrescriptionLine`, `TreatmentOrder`, `TreatmentOrderLine`, `MedicationDose` | Medication catalog (`dci`, `stock`, `threshold`, `expiry`, `allergen_tags`), active treatments, discharge prescriptions, inpatient treatment orders (`draft`/`active`/`stopped`), PRN/scheduled lines, and timestamped administration doses (`scheduled`/`given`/`not_given`/`cancelled`). |
| **EHR, Labs & Clinical Pathways** | `MedicalRecordEntry`, `LabResult`, `FeverPathway`, `DiagnosticHypothesis`, `CareMessage`, `MedicalReport`, `ShiftReport` | Longitudinal dossier entries (encrypted `content`), structured lab results (`CRP`, `LEUCO`, etc.), 5-stage fever workups (`qsofa`, `news2`, `labs_json`), live diagnostic hypotheses (`pros_json`, `cons_json`, `status`), doctor–nurse messages, and signed reports. |
| **Psychology, Prediction & EMS** | `MoodObservation`, `PsychQuestionnaire`, `PsychScore`, `PsychPrescription`, `Prediction`, `AmbulanceMission` | Vision mood observations, tokenized encrypted psych questionnaires (`q9_positive`), continuous wellbeing scores (`0–100`), psychotherapeutic orders, 5-condition crisis predictions (`risk`, `window_json`), and ambulance dispatches (`lat`, `lon`, `eta_at`, `reserved_room`, `track_token`). |
| **Observability & Audit** | `Notification`, `AgentLog`, `AuditLog` | In-app/Telegram alert records, agent reasoning traces (`duration_ms`, `status`), and non-repudiation audit trail (`user`, `role`, `action`, `entity`, `entity_id`, `ip`). |

### 7.2 Entity Relationship Diagram

```mermaid
erDiagram
    PATIENT {
        int id PK
        string patient_id UK
        string code UK
        string first_name "EncryptedStr"
        string last_name "EncryptedStr"
        date birth_date
        string allergies
        string fall_risk
    }
    ADMISSION {
        int id PK
        int patient_id FK
        string room_code
        datetime admitted_at
        datetime discharged_at
        string reason
    }
    ROOM {
        int id PK
        string code UK
        string wing
        bool is_real_instrumented
    }
    RISK {
        int id PK
        int admission_id
        string room_code
        string type
        string severity
        string status
        string dedup_key
        string handled_by
    }
    ACTION_PLAN {
        int id PK
        int risk_id FK
        string summary
        string llm_provider
    }
    ACTION_STEP {
        int id PK
        int plan_id FK
        int order
        string text
        bool done
    }
    FEVER_PATHWAY {
        int id PK
        int risk_id FK
        int admission_id FK
        int patient_pk FK
        string stage
        int qsofa
        int news2
    }
    MEDICAL_RECORD_ENTRY {
        int id PK
        int patient_pk FK
        int admission_id FK
        string type
        string content "EncryptedStr"
        string status
    }
    LAB_RESULT {
        int id PK
        int patient_pk FK
        int entry_id FK
        string code
        float value
        bool abnormal
    }
    DIAGNOSTIC_HYPOTHESIS {
        int id PK
        int patient_pk FK
        int admission_id FK
        string code
        float score
        string status
    }
    CARE_MESSAGE {
        int id PK
        int patient_pk FK
        string author
        string kind
        string body
    }
    MEDICATION {
        int id PK
        string dci
        string brand
        int stock
        int threshold
        string allergen_tags
    }
    TREATMENT_ORDER {
        int id PK
        int admission_id FK
        int patient_pk FK
        string status
    }
    TREATMENT_ORDER_LINE {
        int id PK
        int order_id FK
        int medication_id FK
        string dose
        string route
        bool prn
    }
    MEDICATION_DOSE {
        int id PK
        int line_id FK
        int order_id FK
        int admission_id FK
        int patient_pk FK
        int medication_id FK
        datetime due_at
        string status
    }
    PRESCRIPTION {
        int id PK
        int admission_id FK
        string status
    }
    PRESCRIPTION_LINE {
        int id PK
        int prescription_id FK
        int medication_id FK
        bool allergy_warning
    }
    PSYCH_QUESTIONNAIRE {
        int id PK
        int patient_pk FK
        int admission_id FK
        string token UK
        string answers_json "EncryptedStr"
        bool q9_positive
    }
    PSYCH_SCORE {
        int id PK
        int patient_pk FK
        int admission_id FK
        int wellbeing
        string level
    }
    PREDICTION {
        int id PK
        int patient_pk FK
        int admission_id FK
        string key
        int risk
        string level
    }
    AMBULANCE_MISSION {
        int id PK
        int patient_pk FK
        string ambulance_code
        string emergency_type
        string status
        string reserved_room
        string track_token
    }

    PATIENT ||--o{ ADMISSION : "admitted_in"
    PATIENT ||--o{ MEDICAL_RECORD_ENTRY : "owns_dossier"
    PATIENT ||--o{ LAB_RESULT : "has_labs"
    PATIENT ||--o{ DIAGNOSTIC_HYPOTHESIS : "evaluated_for"
    PATIENT ||--o{ CARE_MESSAGE : "discussed_in"
    PATIENT ||--o{ PSYCH_QUESTIONNAIRE : "completes"
    PATIENT ||--o{ PSYCH_SCORE : "scored_by"
    PATIENT ||--o{ PREDICTION : "monitored_for"
    PATIENT ||--o{ AMBULANCE_MISSION : "transported_by"
    ADMISSION ||--o{ MEDICAL_RECORD_ENTRY : "links_entries"
    ADMISSION ||--o{ TREATMENT_ORDER : "has_inpatient_orders"
    ADMISSION ||--o{ PRESCRIPTION : "has_discharge_rx"
    MEDICAL_RECORD_ENTRY |o--o{ LAB_RESULT : "groups"
    RISK ||--o{ ACTION_PLAN : "planned_by"
    ACTION_PLAN ||--o{ ACTION_STEP : "contains"
    RISK ||--o| FEVER_PATHWAY : "triggers"
    TREATMENT_ORDER ||--o{ TREATMENT_ORDER_LINE : "specifies"
    MEDICATION ||--o{ TREATMENT_ORDER_LINE : "referenced_in"
    MEDICATION ||--o{ PRESCRIPTION_LINE : "dispensed_in"
    PRESCRIPTION ||--o{ PRESCRIPTION_LINE : "contains"
    TREATMENT_ORDER_LINE ||--o{ MEDICATION_DOSE : "schedules"
    TREATMENT_ORDER ||--o{ MEDICATION_DOSE : "tracks"
```

### 7.3 Key Relationships and Business Significance
- **`Patient` → `Admission` → `Room` (`room_code`)**: Separates longitudinal patient identity/history (`Patient`, `MedicalRecordEntry`) from each hospital stay (`Admission`). A patient can have multiple historical admissions, while only one active (`discharged_at IS NULL`) admission occupies a given `Room`.
- **`Risk` → `ActionPlan` → `ActionStep` & `FeverPathway`**: Separates deterministic risk detection (`Risk`) from AI/fallback remediation checklists (`ActionPlan` / `ActionStep`) and specialized multi-stage clinical protocols (`FeverPathway`).
- **`TreatmentOrder` → `TreatmentOrderLine` → `MedicationDose`**: Distinguishes **inpatient hospital orders** (generating time-slotted or PRN nursing administration tasks in `MedicationDose` with overdue escalation) from **discharge prescriptions** (`Prescription` → `PrescriptionLine`).
- **`MedicalRecordEntry` → `LabResult`**: Ties quantitative/qualitative biology rows (`CRP`, `LEUCO`, `PCT`, `LACT`, etc.) to signed or historical dossier entries so both `FeverAgent` and HL7 FHIR `Observation` exports share one source of truth.

---

## 8. Project Structure

```text
Hospitol-Copilot-platform/
├── .dockerignore                    # Docker build exclusions (.env, *.db, *.pt, datasets/, runs/)
├── .env.example                     # Reference configuration template (DB, JWT, LLM, n8n, MQTT, V3 security)
├── .gitignore                       # Ignores *.db, *.pt, .env, logs/, runs/, datasets/
├── CLAUDE.md                        # AI assistant pointer to PROMPT.md
├── Dockerfile                       # Non-root python:3.11-slim container image with HEALTHCHECK
├── LICENSE                          # MIT License
├── PROMPT.md                        # Full functional & technical specification (V1/V2/V3)
├── docker-compose.yml               # Multi-service stack (platform, mosquitto, optional n8n profile)
├── requirements.txt                 # Core Python backend & testing dependencies
├── run-night.ps1 / run-night.sh     # Autonomous build runner scripts
├── train_yolo.py / test_yolo.py     # Standalone 2-class YOLOv8n + DeepFace training/test scripts
│
├── docs/                            # V3 governance, security, and integrity documentation
│   ├── biais.md                     # SADM deterministic confidence formulas & bias analysis
│   ├── integrite-trames.md          # HMAC-SHA256 IoT frame integrity & anti-replay specification
│   └── securite.md                  # RBAC, pseudonymization, AES-256-GCM, TLS 1.3 & AuditLog overview
│
├── n8n/                             # External workflow orchestration definitions
│   ├── README.md                    # n8n setup, credential & fallback documentation
│   ├── build_workflows.py           # Generates 15 n8n JSON workflows from dashboard/app/agents/specs.py
│   └── workflows/                   # 15 importable n8n workflow JSON files (no embedded secrets)
│
├── scripts/                         # Operational & security setup scripts
│   ├── make_cert.py / make-cert.*   # Generates self-signed TLS 1.3 certificates (server.crt / server.key)
│   ├── make_key.py / make-key.*     # Generates EDGE_HMAC_KEY & DATA_ENCRYPTION_KEY safely into .env
│   └── run-docker.ps1 / .sh         # Docker Compose startup & teardown helpers
│
├── contracts/                       # Single source of truth for IoT & simulator messaging
│   ├── integrity.py                 # Standard-lib HMAC-SHA256 Signer, canonical_json, verify()
│   ├── mqtt-topics.md               # Topic catalog, enum definitions, V3 frame signing spec
│   └── schemas/                     # 12 JSON Schema files (vision_*, thermal, env, call, device, cmd*, etc.)
│
├── computer_vision/                 # Offline CV training, evaluation, and inference library
│   ├── README.md                    # CV pipeline documentation
│   ├── pyproject.toml               # Package metadata (hackcure-computer-vision)
│   ├── requirements.txt             # Ultralytics, PyTorch, OpenCV, Pandas
│   ├── configs/                     # datasets.yaml, patient_detection.yaml, temporal.yaml, training.yaml
│   ├── data/
│   │   ├── manifests/               # dataset_audit.json, patient_detection_manifest.csv
│   │   └── processed/patient_detection/  # Harmonized YOLO dataset (train/val/test images & labels)
│   ├── reports/dataset_audit.md     # Audit report across TCC-Person-Fall, Human Fall v2, GMDCSA-24
│   ├── scripts/                     # CLI tools: audit, build, validate, train YOLO/Transformer, eval, export
│   ├── src/
│   │   ├── detection/               # YOLOv8n patient detector
│   │   ├── tracking/                # ByteTrack multi-frame tracker
│   │   ├── temporal/                # MovementAnalyzer, FallDetector, TemporalRiskAnalyzer, AgentAdapter
│   │   ├── face/                    # Discomfort spatial association
│   │   ├── spatial/                 # Normalized bounding-box position calculator
│   │   ├── transformer/             # DINOv2 ViT-S/14 + AttentionPooling classifier
│   │   ├── evaluation/              # Detection & event-level fall metrics + error analysis
│   │   ├── behavior.py              # Unified temporal + optional transformer behavior analyzer
│   │   └── inference.py             # PatientMonitor unified video/image inference pipeline
│   └── tests/test_core.py           # CV core unit tests
│
├── edge/                            # Raspberry Pi 5 edge node (Room 101)
│   ├── main.py                      # Edge runtime loop + blurred MJPEG server
│   ├── calibrate_zones.py           # Interactive bed/door/exit polygon calibration
│   ├── download_ferplus.py          # FER+ ONNX expression model fetcher
│   ├── requirements.txt             # Edge runtime & GPIO/I2C sensor dependencies
│   ├── config/room101.yaml          # Room 101 zones, thresholds, pins, behavior & security config
│   ├── actuators/                   # GPIO buzzer, nightlight, heater/AC LEDs, window servo (with mock fallback)
│   ├── safety/local_rules.py        # Offline autonomous safety rules (fall/call/nightlight/climate)
│   ├── sensors/                     # DHT22 & digital call/door inputs (with mock fallback)
│   ├── thermal/mlx90640.py          # MLX90640 I2C thermal camera head-temperature reader
│   ├── transport/                   # MQTT + HTTP fallback + persistent offline JSONL queue + HMAC signing
│   ├── vision/                      # Pipeline selector (YOLO -> pose -> fake), zone hysteresis, posture mapping
│   ├── systemd/hackcure-edge.service# Systemd unit file for Raspberry Pi deployment
│   └── tests/test_edge.py           # Edge safety, zone, posture, and transport unit tests
│
├── simulator/                       # Multi-room physiological & behavioral simulator
│   ├── engine.py                    # SimEngine, VirtualRoom, Patient Profiles, 1 Hz/2 Hz state emission
│   ├── sim.py                       # Standalone simulator CLI (MQTT or HTTP batch + HMAC signing)
│   ├── vitaldb_replay.py            # VitalDB real-case replayer with synthetic waveform fallback
│   ├── scenarios/                   # 32 YAML files (clinical crises + *_resolves caregiver interventions)
│   └── tests/                       # Simulator engine & integrity unit tests
│
└── dashboard/                       # Central FastAPI server, agents, clinical logic & 3D frontend
    ├── serve.py                     # Dual-stack IPv4+IPv6 launcher with TLS 1.3 support
    ├── server.py                    # ASGI entry point (`uvicorn server:app`)
    ├── healthcheck.py               # HTTP/HTTPS /health probe script
    ├── camera_loop.py               # Standalone YOLOv8n + DINOv2 + DeepFace bridge to /api/ingest
    ├── requirements.txt             # Mirror of root backend dependencies
    ├── app/
    │   ├── main.py                  # FastAPI app factory, lifespan, middleware, /ws, /health
    │   ├── config.py                # Environment settings loader
    │   ├── db.py                    # SQLModel engine, WAL pragmas, migrations
    │   ├── models.py                # 37 SQLModel database tables
    │   ├── seed.py                  # Idempotent demo ward seeder
    │   ├── auth.py                  # JWT HS256 auth & 7-role RBAC permission matrix
    │   ├── privacy.py               # V3 outbound pseudonymization, LogFilter & IdentityGuard
    │   ├── crypto.py                # V3 AES-256-GCM EncryptedStr column & migration
    │   ├── audit.py                 # AuditLog helper & ClientIpMiddleware
    │   ├── bus.py / ws.py / state.py# EventBus, WebSocket ConnectionManager, legacy 3D state cache
    │   ├── contracts.py             # Topic-to-JSON-Schema validator
    │   ├── orchestration.py / n8n.py# n8n webhook dispatcher + local LLM fallback orchestration
    │   ├── care.py / risks.py / resolutions.py / equipment.py / ambulance.py / medical_history.py
    │   ├── agents/                  # 13 asyncio agents + base.py, llm.py, specs.py, plans.py, context.py
    │   ├── api/                     # 29 FastAPI routers + __init__.py
    │   ├── clinical/                # 7 deterministic clinical engines (NEWS2, SpO2, fever, labs, etc.)
    │   ├── fhir/mapping.py          # HL7 FHIR R4 resource & Bundle mappers (LOINC/UCUM/SNOMED)
    │   ├── ingest/                  # handler.py, integrity.py, mqtt.py, http.py
    │   ├── notify/                  # Notification dispatcher & Telegram client
    │   ├── prompts/                 # French clinical system/report prompt templates
    │   └── sim/embedded.py          # In-process simulator runner
    ├── static/                      # Frontend HTML/CSS/JS (Three.js 3D twin, 21 views, v3/ overlays)
    ├── templates/print/             # Jinja2 printable clinical document templates
    └── tests/                       # 28 pytest suites (V1, V2, and V3 integration/unit tests)
```

---

## 9. Technologies and Tools

| Technology | Category | Purpose in the Project |
|---|---|---|
| **Python 3.11+** | Programming Language | Core language for FastAPI backend, 13 async agents, edge runtime, simulator, and CV pipeline |
| **JavaScript (ES6+), HTML5, CSS3** | Programming Languages | Frontend Three.js 3D digital twin, 21 SPA overlay views, WebSocket client, and print stylesheets |
| **FastAPI & Uvicorn** | Backend Framework | REST APIs, HL7 FHIR R4 endpoints, WebSocket `/ws`, ASGI lifespan & middleware (`dashboard/app/main.py`) |
| **SQLModel / SQLAlchemy / Pydantic** | ORM & Data Validation | 37 relational database tables, encrypted columns (`TypeDecorator`), and strict API schemas |
| **SQLite (WAL) / SQL Server (`pyodbc`)** | Databases | Default embedded persistence (`dashboard/clinic.db`) with optional enterprise SQL Server support |
| **Three.js (`r128`) & OrbitControls** | 3D Visualization | Interactive 2-floor clinic digital twin, room equipment animations, patient/staff/ambulance 3D avatars |
| **Chart.js (`4.4.1`) & Leaflet (`1.9.4`)** | Data Visualization & GIS | Real-time vital/device telemetry charts (`views/devices.js`) and ambulance GPS map (`views/ambulances.js`) |
| **Jinja2** | Server Templating | Printable medical reports, prescriptions, shift reports, and dossier summaries (`templates/print/`) |
| **Ultralytics YOLOv8n & ByteTrack** | Computer Vision | Real-time patient posture/fall detection and persistent multi-frame ID tracking |
| **PyTorch, Torchvision & DINOv2 ViT-S/14** | Deep Learning | Transformer-based spatial patch attention pooling for fall/posture risk analysis (`computer_vision/src/transformer/`) |
| **OpenCV, ONNX Runtime (FER+), DeepFace** | Edge Vision & Expression | Video capture, blurred MJPEG preview, and facial discomfort/pain expression estimation |
| **Anthropic SDK (`claude-sonnet-5-5`)** | Generative AI Integration | Optional clinical synthesis, risk plans, and shift/medical draft generation (with `MockLlm` fallback) |
| **n8n (Webhooks & Wait Nodes)** | Workflow Orchestration | Optional external escalation and risk-triage workflow orchestration (`dashboard/app/n8n.py`) |
| **MQTT (`aiomqtt`, `paho-mqtt`) & JSON Schema** | IoT Messaging & Contracts | Pub/sub room telemetry transport with HTTP fallback and 12-schema contract validation |
| **PyJWT, bcrypt, `cryptography` (AES-256-GCM), HMAC-SHA256, TLS 1.3** | Security & Privacy | Role-based JWT auth, password hashing, field encryption at rest, IoT anti-replay, and transport TLS |
| **HL7 FHIR R4 (LOINC, UCUM, SNOMED CT)** | Healthcare Interoperability | Read-only FHIR R4 resource serialization (`Patient`, `Observation`, `Condition`, `AllergyIntolerance`, `MedicationRequest`, `Encounter`, `DocumentReference`, `Bundle`) |
| **VitalDB** | Clinical Dataset Replay | Optional 1 Hz real anonymized vital signs replay (`Solar8000`) with synthetic fallback |
| **Adafruit MLX90640, DHT22, `gpiozero`** | Embedded Hardware I/O | Raspberry Pi 5 thermal camera, environmental sensors, and buzzer/nightlight/HVAC actuator drivers |
| **PyYAML, `httpx`, `requests`, `pytest`, `pytest-asyncio`** | Utilities & Testing | Scenario/edge config parsing, async HTTP clients, and automated test execution (`32` test files) |
| **Docker & Docker Compose** | Deployment & Containers | Non-root `python:3.11-slim` image, `HEALTHCHECK`, Mosquitto & optional `n8n` service orchestration |

---

## 10. Development Work Plan and Roadmap

Based on `PROMPT.md` and the verified codebase/test suites (`dashboard/tests/test_*.py`, `test_v2_*.py`, `test_v3_*.py`), the project has progressed across structured engineering phases:

### Completed Work
- [x] **Phase 1 — Contracts & Core Platform (V1)**: 12 JSON Schemas (`contracts/`), MQTT/HTTP dual ingestion, `EventBus`, WebSocket `/ws`, 3D Three.js digital twin, JWT RBAC (`7` roles), pharmacy/prescriptions/reports, and initial 6 agents (`Vision`, `Vitals`, `Environment`, `Risk`, `FollowUp`, `Report`).
- [x] **Phase 2 — Edge & Computer Vision Pipeline**: Dataset auditing & harmonization (`TCC-Person-Fall-2024`, `Human Fall v2`), YOLOv8n + ByteTrack + DINOv2 ViT-S/14 training/inference code, Raspberry Pi 5 `edge/` runtime with MLX90640 thermal, DHT22, offline `LocalRules`, and JSONL spooling.
- [x] **Phase 3 — Clinical Workflows & Simulator (V2)**: 32 YAML scenarios + VitalDB replay, caregiver `*_resolves` 3D interventions, 5–15 yr medical dossier, 5-stage Fever Pathway, COPD-adjusted SpO2, Live Diagnostics + Doctor–Nurse Care Thread + `TreatmentOrder` / `MedicationDose` MAR, Ambulance GPS/3D dispatch, Psychology screening & continuous scoring, Crisis Prediction (5 conditions), and 13-agent n8n/local orchestration (`specs.py` + `n8n/build_workflows.py`).
- [x] **Phase 4 — Governance, Privacy, Interoperability & Security (V3)**: Outbound pseudonymization + `IdentityGuard` + log scrubber (`privacy.py`), AES-256-GCM field encryption at rest (`crypto.py`), read-only HL7 FHIR R4 API (`api/fhir.py` + `fhir/mapping.py`), HMAC-SHA256 IoT frame integrity (`contracts/integrity.py` + `ingest/integrity.py`), SADM deterministic confidence & clinician decision auditing (`api/sadm.py`), IP-tracked `AuditLog`, TLS 1.3 dual-stack launcher (`serve.py`), and `scripts/make_key.py` / `scripts/make_cert.py`.
- [x] **Phase 5 — Containerization, Docs & Licensing**: Non-root `Dockerfile`, `docker-compose.yml`, `.dockerignore`, `scripts/run-docker.*`, V3 compliance docs (`docs/integrite-trames.md`, `docs/biais.md`, `docs/securite.md`, `n8n/README.md`), and MIT [`LICENSE`](LICENSE).

### Pending / Future Improvements
- [ ] **Trained Model Weights**: `.gitignore` excludes `*.pt` / `*.pth`; train or supply local YOLOv8n (`best.pt`), DINOv2 (`best_transformer.pt`), and FER+ ONNX (`edge/models/ferplus.onnx`) weights (otherwise `edge/` falls back to pose or synthetic mode).
- [ ] **FHIR Write Support & Terminology Mapping**: Extend read-only `/fhir` endpoints to support FHIR write/subscription workflows and coded SNOMED/ICD-10 mappings where currently free-text.
- [ ] **External Key Vault / KMS & Database Encryption**: Upgrade `.env`-based `DATA_ENCRYPTION_KEY` management to KMS/HSM key rotation or full-database encryption (SQLCipher).

---

## 11. Documentation

### Existing Repository Documentation
- [`PROMPT.md`](PROMPT.md) — Complete functional, domain, RBAC, and V1/V2/V3 architectural specification.
- [`contracts/mqtt-topics.md`](contracts/mqtt-topics.md) — Authoritative MQTT topic tree, JSON Schema mapping, enum values, WebSocket protocol, and V3 HMAC-SHA256 frame signing specification.
- [`docs/integrite-trames.md`](docs/integrite-trames.md) — V3 IoT frame integrity (`seq`, `ts`, HMAC-SHA256 `sig`), anti-replay windows, and `/api/integrity` monitoring.
- [`docs/biais.md`](docs/biais.md) — SADM deterministic confidence formulas, human validation governance, and known dataset/simulation biases.
- [`docs/securite.md`](docs/securite.md) — V3 RBAC, outbound pseudonymization, AES-256-GCM at rest, TLS 1.3 in transit, and IP-tracked `AuditLog`.
- [`n8n/README.md`](n8n/README.md) — n8n webhook authentication, credential setup, workflow regeneration (`n8n/build_workflows.py`), and local fallback guide.
- [`computer_vision/README.md`](computer_vision/README.md) — End-to-end CV dataset preparation, YOLOv8n training, evaluation, benchmarking, and ONNX/TorchScript export guide.
- [`computer_vision/reports/dataset_audit.md`](computer_vision/reports/dataset_audit.md) — Quantitative audit of `TCC-Person-Fall-2024`, `Human-Fall-Dataset-v2`, and `GMDCSA-24`.
- [`.env.example`](.env.example) — Documented environment variables for database, JWT, LLM, n8n, MQTT, Telegram, simulator, edge, and V3 compliance switches.

### Runtime API Documentation
- Interactive OpenAPI/Swagger documentation is auto-generated at runtime by FastAPI at `/docs` and `/redoc` when the server is running.

---

## 12. Installation and Execution

### Prerequisites
- **Python 3.11+** (3.10+ supported by `computer_vision`)
- **pip** and virtual environment (`venv`)
- *Optional*: Eclipse Mosquitto MQTT broker (`localhost:1883`), n8n instance (`localhost:5678`), Anthropic API key, Telegram Bot token, SQL Server ODBC Driver 18 (`pyodbc`), Raspberry Pi 5 hardware (camera, MLX90640, DHT22, GPIO).

### 1. Clone and Configure Environment

```bash
git clone https://github.com/7tiwchO/Hospitol-Copilot-platform.git
cd Hospitol-Copilot-platform
```

Create a `.env` file from `.env.example` (never commit `.env` or real keys):

```bash
cp .env.example .env
```

Key environment variables (`.env.example` & `dashboard/app/config.py`):

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_URL` | `sqlite:///dashboard/clinic.db` | SQLite path or SQL Server `mssql+pyodbc://...` connection string |
| `SEED_ON_STARTUP` | `1` | Seeds demo rooms, patients, medications, users, and historical EHR |
| `JWT_SECRET` / `AUTH_REQUIRED` | dev default / `1` | HS256 JWT signing key and authentication enforcement |
| `DEMO_PASSWORD` | `hackcure2026` | Shared demo password for the 7 seeded accounts |
| `LLM_PROVIDER` / `LLM_MODEL` | `mock` (`anthropic` in `.env.example`) / `claude-sonnet-5-5` | Selects `MockLlm` (offline) or `AnthropicLlm` (requires `ANTHROPIC_API_KEY`) |
| `N8N_ENABLED` / `N8N_BASE_URL` | `false` (`true` in `.env.example`) / `http://localhost:5678` | Optional external n8n workflow orchestration |
| `MQTT_ENABLED` / `MQTT_HOST` / `MQTT_PORT` | `1` / `localhost` / `1883` | Optional MQTT broker connection |
| `EMBEDDED_SIM` / `SIM_SPEED` | `1` / `1.0` | Runs the 4-room ward simulator inside the backend process |
| `PSEUDONYMIZE_OUTBOUND` | `1` | Scrubs patient names from LLM, n8n, Telegram, and logs |
| `FHIR_ENABLED` / `SADM_ENABLED` | `1` / `1` | Enables `/fhir/*` and `/api/sadm/*` V3 endpoints |
| `EDGE_HMAC_KEY` | *(empty = demo mode)* | 32-byte hex or URL-safe base64 key for IoT frame HMAC-SHA256 verification |
| `DATA_ENCRYPTION_KEY` | *(empty = plaintext demo)* | 32-byte URL-safe base64 or 64-char hex key for AES-256-GCM DB encryption |
| `HTTPS` | `false` | Enables TLS 1.3 in `dashboard/serve.py` when cert/key files exist |

Generate strong V3 keys (`EDGE_HMAC_KEY` and `DATA_ENCRYPTION_KEY`) and self-signed TLS 1.3 certificates:
```bash
# Populate empty V3 keys in .env without overwriting existing secrets
python scripts/make_key.py --write
# Or on Linux/macOS / Windows:
# ./scripts/make-key.sh --write   |   .\scripts\make-key.ps1 --write

# Optional: generate self-signed TLS 1.3 cert/key in dashboard/certs/
python scripts/make_cert.py
```

### 2. Docker Deployment (Recommended for Full Stack)

```bash
# Start platform + Mosquitto MQTT broker
docker compose up -d --build

# Start platform + Mosquitto + n8n orchestration profile
docker compose --profile n8n up -d --build
# Helper scripts: ./scripts/run-docker.sh [--n8n|--down]  |  .\scripts\run-docker.ps1 [-WithN8n|-Down]
```

To regenerate the 15 n8n workflow JSON files from `dashboard/app/agents/specs.py`:
```bash
python n8n/build_workflows.py
```

### 3. Local Python Installation & Server Startup

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Start the server (recommended dual-stack IPv4+IPv6 launcher):
```bash
cd dashboard
python serve.py --port 8000
```
Or directly via Uvicorn:
```bash
cd dashboard
uvicorn server:app --reload --host 0.0.0.0 --port 8000
```
Access the dashboard at `http://localhost:8000` (or `https://localhost:8000` with `HTTPS=true`), WebSocket at `ws://localhost:8000/ws`, health probe at `http://localhost:8000/health`, and OpenAPI docs at `http://localhost:8000/docs`.

### 4. Run the Edge Node or Standalone Simulator (Optional)

**Edge Node (PC simulation without Raspberry Pi hardware):**
```bash
pip install -r edge/requirements.txt
python edge/main.py --fake --server http://localhost:8000
```

**Edge Node (Raspberry Pi 5 / Video file):**
```bash
python edge/main.py --config edge/config/room101.yaml
```

**Standalone Simulator (`simulator/sim.py`):**
```bash
python simulator/sim.py --server http://localhost:8000 --scenario fall_demo --speed 2
```

**Computer Vision Pipeline (`computer_vision/`):**
```bash
cd computer_vision
pip install -r requirements.txt
python scripts/smoke_test.py
python scripts/run_inference.py --source path/to/video.mp4
```

### 5. Run Tests

```bash
# Backend tests (from repository root or dashboard/)
pytest dashboard/tests

# Edge & Simulator tests
pytest edge/tests simulator/tests

# Computer Vision tests
pytest computer_vision/tests
```

---

## 13. Contribution Guidelines

1. **Fork & Branch**: Fork the repository and create a focused feature branch (`git checkout -b feat/<topic>` or `fix/<topic>`).
2. **Preserve Contracts & Determinism**:
   - Any new telemetry topic or payload field must be reflected in `contracts/schemas/*.json` and `contracts/mqtt-topics.md`.
   - Keep clinical detection, severity scoring, and safety thresholds deterministic inside `dashboard/app/clinical/` or `agents/plans.py`; never delegate safety decisions to an LLM.
   - Maintain Privacy-by-Design rules: route all outbound external payloads through `privacy.outbound()`.
3. **Avoid SQLite Write Contention**: Never perform `await` network/I/O operations inside an active `session_scope()` write transaction.
4. **Verify Changes**: Run the relevant pytest suites (`dashboard/tests`, `edge/tests`, `simulator/tests`, `computer_vision/tests`) before opening a pull request.
5. **Submit Pull Request**: Describe the clinical/technical scope, affected modules, and test results clearly in your PR description.

---

## 14. Project Information

- **Project Status**: Active prototype / V3 feature-complete codebase (`dashboard` v2.0.0 in `config.py` with V2 clinical modules, V3 governance/FHIR/integrity, Docker Compose stack, and n8n workflow definitions).
- **Repository**: [7tiwchO/Hospitol-Copilot-platform](https://github.com/7tiwchO/Hospitol-Copilot-platform)
- **License**: Released under the MIT License — see [`LICENSE`](LICENSE).
- **Acknowledgments & Open Data References**:
  - **NEWS2**: Scoring rules based on the Royal College of Physicians NEWS2 (2017) standard.
  - **VitalDB**: Physiological waveform replay integration (`https://vitaldb.net`, CC BY 4.0).
  - **Computer Vision Datasets**: Audited and mapped from `TCC-Person-Fall-2024`, `Human Fall Dataset v2`, and `GMDCSA-24`.
  - **Standards & Open Source**: HL7 FHIR R4, LOINC, UCUM, SNOMED CT, Three.js, FastAPI, SQLModel, Ultralytics YOLOv8, and DINOv2.
