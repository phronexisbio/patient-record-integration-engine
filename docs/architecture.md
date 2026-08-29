# Architecture

## Overview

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
         │        DATA HARMONIZATION           │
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

## Walkthrough

A single run of `src/pipeline.py` (invoked by `./scripts/bootstrap.sh`) carries five deliberately-discrepant synthetic patients through every stage above, end to end:

1. **Ingestion** (`src/ingestion/`) pulls each patient's record from three independent, deliberately inconsistent sources — an HL7v2 feed (ADT admit + ORU lab result, plus an RDS pharmacy fill for one patient), a CCDA document, and a live FHIR R4 test server (seeded from Synthea's native output) — into a common, source-agnostic intermediate representation (`src/common/models.py`). Ingestion is deliberately "dumb": it extracts whatever a source encodes without judging whether it's right.

2. **Identity resolution** (`src/identity_resolution/`) decides which of those per-source records describe the same real patient. A deterministic pass matches on MRN or SSN; a probabilistic pass (Jaro-Winkler name/DOB/address similarity via `recordlinkage`) catches records lacking a shared strong identifier. Every comparison — match or not — gets an explicit confidence tier and is persisted to Postgres (`match_registry.py`), never silently assumed.

3. **Harmonization** (`src/harmonization/`) is the module this project treats as a first-class, auditable pipeline stage rather than an implementation detail of assembly. Four sub-stages — structural shape-mapping into FHIR, terminology normalization to SNOMED CT/LOINC/RxNorm, UCUM unit and ISO 8601 date/time normalization, and same-fact-different-source conflict resolution — each log every decision (source, original value, harmonized value, rule, confidence) to a structured log rolled up into [`docs/harmonization_decisions.md`](harmonization_decisions.md).

4. **Longitudinal assembly** (`src/assembly/`) clusters identity resolution's match decisions into resolved real-world patients, merges each cluster's per-source identity into one canonical `Patient`, and writes every harmonized clinical resource into the HAPI FHIR server — tagged with a `source_file_ref` identifier and a real FHIR `Provenance` resource pointing back to its origin. Writes are idempotent (FHIR conditional-update, keyed on that identifier): re-running the pipeline against an already-populated server upserts in place rather than duplicating.

5. **Proof-of-value analysis** (`src/analysis/`) queries the now-assembled store for one resolved patient's medications across all three sources and produces one deduplicated, chronologically ordered list — the concrete demonstration that identity resolution and harmonization actually worked, written to [`docs/medication_reconciliation.md`](medication_reconciliation.md).

## Data stores

- **HAPI FHIR** (`hapiproject/hapi`, pinned tag, embedded H2) holds both the FHIR-native "source" data (seeded from Synthea to simulate a live EHR's FHIR API) and this project's own assembled/harmonized output — the two are distinguished by identifier tags and `Provenance`, not separate servers, matching how a real interoperability engine typically writes merged records back into the same clinical data repository the sources came from.
- **Postgres** (pinned tag) holds only this project's own metadata: the identity-resolution match registry.

## Reproducibility

See [Section 0b of the build plan](BUILD_PLAN.md#0b-reproducibility-requirements-apply-across-every-phase) and the README's Reproducibility section. In short: every random/nondeterministic input (Synthea's seed and reference date, the probabilistic matcher's algorithms) is fixed, every write is idempotent, and `scripts/check_reproducibility.sh` verifies that two full pipeline runs from a clean Docker state produce byte-identical output (aside from timestamps).
