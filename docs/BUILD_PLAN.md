# Build Plan: Longitudinal Patient Record Integration Engine
### FHIR-Native, TEFCA-Aware Clinical Data Interoperability Project

This file is written to be handed directly to Claude Code as an execution plan. It expands the original project spec with an explicit **Data Harmonization** layer (previously implicit inside "harmonization into FHIR R4") so it is its own first-class module — matching the pattern used across the rest of the portfolio, where harmonization is always a distinct, auditable pipeline stage, not something bundled into ingestion or identity resolution.

---

## 0. Guardrails (read first, do not violate)

- **No real patient data (PHI), ever.** Only Synthea-generated synthetic patients and public test/sandbox FHIR servers designed to accept synthetic data.
- Every identity match, every harmonization decision, and every terminology mapping must be **logged with a confidence score and a source reference** — never silently applied. This is the project's core differentiator; do not let it become an implementation detail.
- Prefer real, standard tools over bespoke reimplementations (HAPI FHIR over a custom store, `fhir.resources`/`fhirclient` over hand-rolled resource construction, standard vocabularies over ad hoc code lists).
- Every module should be independently runnable and independently testable. Claude Code should be able to `pytest` each module in isolation before wiring the pipeline end to end.

---

## 0b. Reproducibility Requirements (apply across every phase)

Reproducibility is a deliverable, not an afterthought — a client evaluating this project should be able to clone the repo, run one command, and get byte-for-byte-comparable output on a second run. Concretely:

- **Pin everything.** Exact versions in `pyproject.toml` (or a `requirements.txt` with hashes via `pip-compile`/`uv`), a pinned HAPI FHIR Docker image tag (never `:latest`), a pinned Postgres image tag, and a pinned Synthea version/commit.
- **Fix all randomness.** Synthea's patient generator, and any probabilistic identity-matching library (`recordlinkage`, `jellyfish`, etc.), must be run with an explicit fixed seed, set once in `src/common/config.py` and referenced everywhere — never a bare `random.random()` or an unseeded library default.
- **Version the synthetic dataset itself.** Commit the exact Synthea seed/config used to generate `data/synthea_raw/`, or commit the generated data directly (it's synthetic — safe to check in) so ingestion always runs against the same fixture set rather than freshly regenerated data that could drift between runs.
- **Deterministic ordering everywhere it matters.** Sort keys explicitly before writing the harmonization log, the match registry, and the medication reconciliation output — dict/set iteration order and unsorted DB reads are the most common silent source of non-reproducible diffs.
- **One-command bootstrap.** A single `make setup` / `./scripts/bootstrap.sh` that: builds the pinned Docker stack, generates (or restores) the synthetic dataset, runs the full pipeline, and runs the test suite — no manual steps, no "run these three scripts in the right order" left implicit.
- **Idempotent pipeline runs.** Re-running the full pipeline against a fresh HAPI FHIR instance must produce identical resource content and identical harmonization-log output; re-running against an *already-populated* instance must upsert (per `provenance.py`'s source_file_ref) rather than duplicate resources.
- **Record the environment alongside the output.** Have the pipeline write a small `run_manifest.json` (dependency versions, Synthea seed, git commit hash, timestamp) next to `docs/harmonization_decisions.md` each run, so any given output can be traced back to exactly the code and data that produced it.
- **CI check.** A CI job (or a documented local step if CI isn't set up) that runs the full pipeline twice from a clean state and diffs the two `harmonization_decisions.md` / `run_manifest.json` outputs to catch reproducibility regressions before they ship.

---

## 1. Architecture Overview

```
┌──────────────┐   ┌──────────────┐   ┌──────────────┐
│  HL7v2 feeds │   │ CCDA docs    │   │ FHIR R4 API  │      INGESTION
│  (ADT, ORU)  │   │  (XML)       │   │  (HAPI/synth)│
└──────┬───────┘   └──────┬───────┘   └──────┬───────┘
       │                  │                  │
       └──────────┬───────┴──────────┬───────┘
                   ▼                  ▼
         ┌────────────────────────────────────┐
         │      IDENTITY RESOLUTION            │   deterministic + probabilistic
         │  (MRN/SSN exact match; name+DOB+addr│   match, confidence-scored,
         │   probabilistic fallback)            │   never silently assumed
         └──────────────────┬───────────────────┘
                             ▼
         ┌────────────────────────────────────┐
         │        DATA HARMONIZATION           │   ← NEW, explicit module
         │  - Structural harmonization         │      (schema/shape → FHIR)
         │  - Terminology harmonization        │      (SNOMED/LOINC/ICD-10/RxNorm)
         │  - Unit & value harmonization        │      (UCUM units, date/time, coded booleans)
         │  - Conflict & duplicate resolution   │      (same fact, different sources)
         │  - Harmonization decision log        │      (every transform logged)
         └──────────────────┬───────────────────┘
                             ▼
         ┌────────────────────────────────────┐
         │   LONGITUDINAL FHIR ASSEMBLY        │   one Patient timeline,
         │   + PROVENANCE                      │   source_file_ref on every
         │                                      │   resource, stored in HAPI FHIR
         └──────────────────┬───────────────────┘
                             ▼
         ┌────────────────────────────────────┐
         │   PROOF-OF-VALUE ANALYSIS           │   medication reconciliation
         │   (medication reconciliation view)  │   view across all 3 sources
         └────────────────────────────────────┘
```

The key structural change from the original spec: **Data Harmonization is pulled out as its own module between Identity Resolution and FHIR Assembly**, with its own subcomponents, its own tests, and its own decision log — rather than being folded into "harmonization into FHIR R4" as a step of assembly.

---

## 2. Repository Structure

```
patient-record-integration-engine/
├── README.md
├── build_plan.md                      # this file
├── docker-compose.yml                 # HAPI FHIR server + Postgres
├── pyproject.toml
├── data/
│   ├── synthea_raw/                   # Synthea-generated synthetic patients
│   ├── hl7v2_feeds/                   # sample ADT/ORU messages
│   └── ccda_docs/                     # sample CCDA XML documents
├── src/
│   ├── ingestion/
│   │   ├── hl7v2_parser.py
│   │   ├── ccda_parser.py
│   │   └── fhir_client.py
│   ├── identity_resolution/
│   │   ├── deterministic_match.py
│   │   ├── probabilistic_match.py
│   │   ├── confidence_scoring.py
│   │   └── match_registry.py          # Postgres-backed match table
│   ├── harmonization/                 # ← the new explicit module
│   │   ├── structural_mapper.py       # source shape -> FHIR resource shape
│   │   ├── terminology_mapper.py      # SNOMED CT / LOINC / ICD-10 / RxNorm
│   │   ├── unit_mapper.py             # UCUM units, date/time normalization
│   │   ├── conflict_resolver.py       # same-fact-different-source resolution
│   │   └── harmonization_log.py       # structured decision log (every transform)
│   ├── assembly/
│   │   ├── longitudinal_builder.py    # builds one Patient timeline
│   │   └── provenance.py              # source_file_ref, lineage metadata
│   ├── analysis/
│   │   └── medication_reconciliation.py
│   └── common/
│       ├── models.py                  # Pydantic wrappers around fhir.resources
│       └── config.py
├── tests/
│   ├── test_ingestion/
│   ├── test_identity_resolution/
│   ├── test_harmonization/            # dedicated test suite for the new module
│   ├── test_assembly/
│   └── test_analysis/
└── docs/
    ├── compliance_note.md             # synthetic-data-only statement, prominent
    ├── harmonization_decisions.md     # human-readable rollup of the decision log
    └── architecture.md
```

---

## 3. Phased Build Plan

### Phase 0 — Environment & Data Setup
- [ ] `docker-compose.yml`: HAPI FHIR server (Java, via Docker, **pinned image tag**, no Java dev needed) + Postgres (**pinned image tag**) for match/provenance metadata.
- [ ] Pin Synthea version/commit; install and generate a synthetic patient cohort with a **fixed, documented seed** (target: 25–50 patients, some with multi-encounter histories to stress-test longitudinal assembly).
- [ ] Commit the generated synthetic cohort (or the exact seed/config to regenerate it) so `data/synthea_raw/` is a fixed fixture, not regenerated fresh each run.
- [ ] From the same synthetic cohort, derive: (a) FHIR R4 bundles (Synthea native output), (b) a small set of hand-crafted or converted HL7v2 ADT/ORU messages, (c) a small set of CCDA XML documents — deliberately introducing realistic discrepancies (different name spellings, missing SSN in one source, slightly different DOB formatting) so identity resolution and harmonization have real work to do. Commit these too.
- [ ] Set up `pyproject.toml`/lockfile with pinned, hash-checked dependency versions.
- [ ] Write a `scripts/bootstrap.sh` (or `Makefile`) one-command setup: build stack → load fixtures → run pipeline → run tests.
- [ ] Write `docs/compliance_note.md` first, prominently, before any other code — synthetic-data-only statement.

### Phase 1 — Ingestion Layer
- [ ] `hl7v2_parser.py` using `hl7apy` or `python-hl7`: parse ADT (admit/discharge/transfer) and ORU (lab result) messages into intermediate Python objects.
- [ ] `ccda_parser.py` using `lxml`: parse CCDA XML into intermediate objects (problem list, medication list, allergies, encounters).
- [ ] `fhir_client.py` using `fhirclient` or raw REST calls: pull `Patient`, `Encounter`, `Observation`, `Condition`, `MedicationRequest` from a FHIR R4 test server.
- [ ] Each parser outputs to a **common intermediate representation** (not yet FHIR-shaped) — this is what the harmonization module consumes. Keep ingestion "dumb": it extracts, it does not normalize.
- [ ] Tests: one fixture file per source type, assert correct field extraction.

### Phase 2 — Identity Resolution
- [ ] `deterministic_match.py`: exact match on MRN, SSN-last-4 where present.
- [ ] `probabilistic_match.py`: name + DOB + address fuzzy matching (e.g. Jaro-Winkler or `recordlinkage` library) for records lacking strong identifiers — seeded/deterministic per Section 0b, no run-to-run variance in match scores.
- [ ] `confidence_scoring.py`: every match gets an explicit confidence tier (exact / high-confidence probabilistic / low-confidence probabilistic / no match), never silently assumed.
- [ ] `match_registry.py`: persist matches to Postgres with source references, confidence, and timestamp.
- [ ] Tests: deliberately include ambiguous cases in fixture data (same name, different DOB; same DOB, misspelled name) and assert the resolver flags them correctly rather than guessing.

### Phase 3 — Data Harmonization (the expanded module)
This is the phase that directly answers "add data harmonization" — build it as four distinct, testable sub-stages, each logging its own decisions:

- [ ] **3a. Structural harmonization** (`structural_mapper.py`): map each source's intermediate representation into FHIR R4 resource shapes (`Patient`, `Encounter`, `Observation`, `Condition`, `MedicationRequest`). This is shape-mapping only — field X in HL7v2 PID segment → field Y in FHIR `Patient`, etc.
- [ ] **3b. Terminology harmonization** (`terminology_mapper.py`): normalize clinical codes into standard vocabularies — SNOMED CT for conditions, LOINC for lab observations, ICD-10 where source data uses it, RxNorm for medications. Where a source uses a local/proprietary code, map it explicitly and log the mapping source (e.g. a lookup table vs. an inferred match).
- [ ] **3c. Unit & value harmonization** (`unit_mapper.py`): normalize units to UCUM (e.g. mg/dL vs mmol/L for labs), normalize date/time formats and timezones across HL7v2 (often local, ambiguous formats), CCDA, and FHIR (ISO 8601), normalize coded booleans/nulls (HL7v2's null-handling conventions differ from FHIR's).
- [ ] **3d. Conflict & duplicate resolution** (`conflict_resolver.py`): when the same fact appears from two sources with different values (e.g. two different "current medication list" entries for the same drug from FHIR API vs. CCDA), apply an explicit resolution rule (most recent source wins, or flag for manual review) — never a silent overwrite.
- [ ] **3e. Harmonization decision log** (`harmonization_log.py`): every transform from 3a–3d writes a structured log entry (source, field, original value, harmonized value, rule applied, confidence). Roll this up into `docs/harmonization_decisions.md` as a human-readable artifact — this is a first-class deliverable, not a debug log.
- [ ] Tests: for each sub-stage, assert both the "clean" case (unambiguous mapping) and at least one "hard" case (unmapped local code, unit mismatch, conflicting values) is handled explicitly rather than dropped or guessed.

### Phase 4 — Longitudinal Assembly & Provenance
- [ ] `longitudinal_builder.py`: given a resolved identity and its harmonized resources from all three sources, assemble one longitudinal `Patient` timeline.
- [ ] `provenance.py`: every resource retains a `source_file_ref` (or FHIR `Provenance` resource) pointing back to its original source system and message/document ID.
- [ ] Write assembled resources into the HAPI FHIR server via standard FHIR REST `create`/`update` operations — not a bespoke relational schema. Use `source_file_ref` to detect existing resources and **upsert rather than duplicate** on re-run (idempotency, Section 0b).
- [ ] Tests: assert that querying the FHIR server for a resolved patient returns resources from all three original sources, each traceable back to its origin. Include a test that runs assembly twice and asserts no duplicate resources are created.

### Phase 5 — Proof-of-Value Analysis
- [ ] `medication_reconciliation.py`: pull active medications from the FHIR API source, historical medications from CCDA, and a pharmacy-fill event from an HL7v2 feed; produce one deduplicated, chronologically ordered medication list for a resolved patient.
- [ ] This should visibly depend on both identity resolution and harmonization having succeeded — use it as the integration test for the whole pipeline.

### Phase 6 — Documentation & Packaging
- [ ] `docs/architecture.md`: the diagram in Section 1 above, plus a short walkthrough.
- [ ] `docs/harmonization_decisions.md`: generated rollup from the harmonization log (Phase 3e), not hand-written.
- [ ] `run_manifest.json`: generated each pipeline run per Section 0b (dependency versions, Synthea seed, git commit hash, timestamp).
- [ ] `README.md`: quickstart using the one-command bootstrap (`./scripts/bootstrap.sh`), plus the trust-building framing paragraph from the original spec, plus a short "Reproducibility" section pointing at Section 0b's guarantees.
- [ ] Confirm `docs/compliance_note.md` is prominent (linked from README, not buried).

---

## 4. Dependencies

```
hl7apy or python-hl7      # HL7v2 parsing
lxml                       # CCDA XML parsing
fhir.resources             # Pydantic-based FHIR R4 resource models
fhirclient                 # FHIR REST client (alternative/complement to fhir.resources)
recordlinkage or jellyfish # probabilistic identity matching
psycopg2 / SQLAlchemy      # Postgres for match registry + harmonization log
pytest                     # testing
```

HAPI FHIR runs via Docker (Java-based, no local Java dev environment required) — defined in `docker-compose.yml` alongside Postgres.

---

## 5. Definition of Done

- [ ] Pipeline runs end to end on the synthetic cohort with zero manual intervention.
- [ ] At least one deliberately ambiguous identity case is correctly flagged (not silently resolved) and one deliberately conflicting harmonization case is correctly logged and resolved per an explicit rule.
- [ ] `docs/harmonization_decisions.md` is generated (not hand-written) and readable by a non-engineer reviewer.
- [ ] Medication reconciliation view for at least one resolved patient correctly merges data from all three source types.
- [ ] `docs/compliance_note.md` is prominent and accurate.
- [ ] Every module has a passing test suite; `pytest` runs clean from repo root.
- [ ] Running the full pipeline twice from a clean state produces identical `harmonization_decisions.md` and identical FHIR resource content (verified by the CI reproducibility check in Section 0b).
- [ ] All dependencies, Docker images, and the Synthea dataset/seed are pinned and committed or documented; a fresh clone + `./scripts/bootstrap.sh` reproduces the same result with no manual steps.
