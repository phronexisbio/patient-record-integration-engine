# Harmonization Decisions

Generated 2026-08-29T01:59:53.447466+00:00 by src/harmonization/harmonization_log.py from the committed fixture set -- not hand-written. Every row here is one logged transform: what the source said, what it was harmonized to, and the rule that decided it. Nothing in this pipeline changes a value silently.

**Total decisions logged: 2430**
**Flagged for manual review (confidence 0.0): 0**

## Summary

Most of the volume below is routine (a lab value's code gets tagged with its vocabulary, a date gets reformatted) -- this table is the fast way to see *what kinds* of decisions were made before reading individual rows.

| Stage | Rule applied | Count |
|---|---|---|
| Conflict & Duplicate Resolution | most_recent_source_wins | 45 |
| Conflict & Duplicate Resolution | single_source_no_conflict | 4 |
| Conflict & Duplicate Resolution | consistent_across_sources | 3 |
| Structural Harmonization | field_rename:code->Observation.code | 451 |
| Structural Harmonization | passthrough:already_valid_fhir_status | 446 |
| Structural Harmonization | field_rename:class_or_type_raw->Encounter.class | 108 |
| Structural Harmonization | field_rename:code->Condition.code | 95 |
| Structural Harmonization | field_rename:code->MedicationRequest.medicationCodeableConcept | 55 |
| Structural Harmonization | passthrough:status_raw | 54 |
| Structural Harmonization | deferred_to_unit_mapper | 21 |
| Structural Harmonization | field_rename:mrn->Patient.identifier | 21 |
| Structural Harmonization | field_rename:name | 21 |
| Structural Harmonization | lookup_table:hl7v2_admin_sex | 16 |
| Structural Harmonization | field_rename:address | 15 |
| Structural Harmonization | field_rename:ssn->Patient.identifier | 12 |
| Structural Harmonization | passthrough_or_default | 5 |
| Structural Harmonization | lookup_table:hl7v2_obx11_result_status | 5 |
| Structural Harmonization | inferred:dispense_event_implies_completed | 1 |
| Terminology Harmonization | already_canonical | 585 |
| Terminology Harmonization | lookup_table:known_code_system_alias | 16 |
| Unit & Value Harmonization | already_ucum | 243 |
| Unit & Value Harmonization | lookup_table:ucum_alias | 208 |

## Structural Harmonization

| Source | Resource | Field | Original | Harmonized | Rule | Confidence |
|---|---|---|---|---|---|---|
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Condition | code | 224299000 (SNOMED CT) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | MedicationRequest | medicationCodeableConcept | 314076 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | address | 287 Johnson Loaf Unit 75 | {'line': ['287 Johnson Loaf Unit 75'], 'city': 'Worcester', 'state': 'MA', 'postalCode': '01545'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | birthDate | 19740204 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | identifier[mrn] | 1984dc2c-3b9b-3612-1299-e543df7b3300 | 1984dc2c-3b9b-3612-1299-e543df7b3300 | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | name | Hudson301, ['Alvaro283'] | {'family': 'Hudson301', 'given': ['Alvaro283']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Condition | code | 446096008 (SNOMED CT) | Condition.code.coding[0]=446096008 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | MedicationRequest | medicationCodeableConcept | 665078 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=665078 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | address | 384 Graham Station Apt 70 | {'line': ['384 Graham Station Apt 70'], 'city': 'Newton', 'state': 'MA', 'postalCode': '02462'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | birthDate | 20061125 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | identifier[mrn] | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | name | Schuppe920, ['Alyssa971'] | {'family': 'Schuppe920', 'given': ['Alyssa971']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Condition | code | 314529007 (SNOMED CT) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | MedicationRequest | medicationCodeableConcept | 997488 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=997488 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | address | 941 Goldner Ranch | {'line': ['941 Goldner Ranch'], 'city': 'Woburn', 'state': 'MA', 'postalCode': '01890'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | birthDate | 20200421 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | identifier[mrn] | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | identifier[ssn] | 999-23-4364 | 999-23-4364 | field_rename:ssn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | name | Chavarría957, ['Amalia471'] | {'family': 'Chavarría957', 'given': ['Amalia471']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Condition | code | 473461003 (SNOMED CT) | Condition.code.coding[0]=473461003 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | MedicationRequest | medicationCodeableConcept | 2001499 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=2001499 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | address | 204 Tillman Estate Apt 98 | {'line': ['204 Tillman Estate Apt 98'], 'city': 'East Dennis', 'state': 'MA', 'postalCode': '02641'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | birthDate | 19561031 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | identifier[mrn] | 1c1bfe1d-299d-eab4-8f92-3862a169086e | 1c1bfe1d-299d-eab4-8f92-3862a169086e | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | identifier[ssn] | 999-65-5993 | 999-65-5993 | field_rename:ssn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | name | Homenick806, ['Amber507'] | {'family': 'Homenick806', 'given': ['Amber507']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Condition | code | 105531004 (SNOMED CT) | Condition.code.coding[0]=105531004 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | MedicationRequest | medicationCodeableConcept | 314076 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | address | 580 Kihn Pathway | {'line': ['580 Kihn Pathway'], 'city': 'Wilbraham', 'state': 'MA', 'postalCode': '01095'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | birthDate | 19710420 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | identifier[mrn] | adad1a91-8f04-66f2-733a-85e71ca30aac | adad1a91-8f04-66f2-733a-85e71ca30aac | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | identifier[ssn] | 999-17-4768 | 999-17-4768 | field_rename:ssn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | name | Hartmann983, ['Arnold338'] | {'family': 'Hartmann983', 'given': ['Arnold338']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 224299000 (http://snomed.info/sct) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 162864005 (http://snomed.info/sct) | Condition.code.coding[0]=162864005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 40055000 (http://snomed.info/sct) | Condition.code.coding[0]=40055000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 39898005 (http://snomed.info/sct) | Condition.code.coding[0]=39898005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 78275009 (http://snomed.info/sct) | Condition.code.coding[0]=78275009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 714628002 (http://snomed.info/sct) | Condition.code.coding[0]=714628002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 59621000 (http://snomed.info/sct) | Condition.code.coding[0]=59621000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 271737000 (http://snomed.info/sct) | Condition.code.coding[0]=271737000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 237602007 (http://snomed.info/sct) | Condition.code.coding[0]=237602007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | D21.9 (http://hl7.org/fhir/sid/icd-10) | Condition.code.coding[0]=D21.9 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 423315002 (http://snomed.info/sct) | Condition.code.coding[0]=423315002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 10939881000119105 (http://snomed.info/sct) | Condition.code.coding[0]=10939881000119105 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 266948004 (http://snomed.info/sct) | Condition.code.coding[0]=266948004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 195662009 (http://snomed.info/sct) | Condition.code.coding[0]=195662009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 444814009 (http://snomed.info/sct) | Condition.code.coding[0]=444814009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 160904001 (http://snomed.info/sct) | Condition.code.coding[0]=160904001 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 431855005 (http://snomed.info/sct) | Condition.code.coding[0]=431855005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 127013003 (http://snomed.info/sct) | Condition.code.coding[0]=127013003 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | IMP | IMP | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 562251 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=562251 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 106892 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=106892 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 106892 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=106892 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8310-5 (http://loinc.org) | Observation.code.coding[0]=8310-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2345-7 (http://loinc.org) | Observation.code.coding[0]=2345-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 3094-0 (http://loinc.org) | Observation.code.coding[0]=3094-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2160-0 (http://loinc.org) | Observation.code.coding[0]=2160-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 17861-6 (http://loinc.org) | Observation.code.coding[0]=17861-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2951-2 (http://loinc.org) | Observation.code.coding[0]=2951-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2823-3 (http://loinc.org) | Observation.code.coding[0]=2823-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2075-0 (http://loinc.org) | Observation.code.coding[0]=2075-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2028-9 (http://loinc.org) | Observation.code.coding[0]=2028-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 33914-3 (http://loinc.org) | Observation.code.coding[0]=33914-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5792-7 (http://loinc.org) | Observation.code.coding[0]=5792-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20505-4 (http://loinc.org) | Observation.code.coding[0]=20505-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5797-6 (http://loinc.org) | Observation.code.coding[0]=5797-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5811-5 (http://loinc.org) | Observation.code.coding[0]=5811-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5803-2 (http://loinc.org) | Observation.code.coding[0]=5803-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5804-0 (http://loinc.org) | Observation.code.coding[0]=5804-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 44261-6 (http://loinc.org) | Observation.code.coding[0]=44261-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2345-7 (http://loinc.org) | Observation.code.coding[0]=2345-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 3094-0 (http://loinc.org) | Observation.code.coding[0]=3094-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2160-0 (http://loinc.org) | Observation.code.coding[0]=2160-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 17861-6 (http://loinc.org) | Observation.code.coding[0]=17861-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2951-2 (http://loinc.org) | Observation.code.coding[0]=2951-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2823-3 (http://loinc.org) | Observation.code.coding[0]=2823-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2075-0 (http://loinc.org) | Observation.code.coding[0]=2075-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2028-9 (http://loinc.org) | Observation.code.coding[0]=2028-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 33914-3 (http://loinc.org) | Observation.code.coding[0]=33914-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5792-7 (http://loinc.org) | Observation.code.coding[0]=5792-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20505-4 (http://loinc.org) | Observation.code.coding[0]=20505-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5797-6 (http://loinc.org) | Observation.code.coding[0]=5797-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5811-5 (http://loinc.org) | Observation.code.coding[0]=5811-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5803-2 (http://loinc.org) | Observation.code.coding[0]=5803-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 5804-0 (http://loinc.org) | Observation.code.coding[0]=5804-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | address | 287 Johnson Loaf Unit 75 | {'line': ['287 Johnson Loaf Unit 75'], 'city': 'Worcester', 'state': 'MA', 'postalCode': '01545'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | birthDate | 1974-02-04 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | gender | male | male | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | identifier[mrn] | 1984dc2c-3b9b-3612-1299-e543df7b3300 | 1984dc2c-3b9b-3612-1299-e543df7b3300 | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | identifier[ssn] | 999-65-9793 | 999-65-9793 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | name | Hudson301, ['Alvaro283', 'Nathan164'] | {'family': 'Hudson301', 'given': ['Alvaro283', 'Nathan164']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 446096008 (http://snomed.info/sct) | Condition.code.coding[0]=446096008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 233678006 (http://snomed.info/sct) | Condition.code.coding[0]=233678006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 5689008 (http://snomed.info/sct) | Condition.code.coding[0]=5689008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 1085991000119107 (http://snomed.info/sct) | Condition.code.coding[0]=1085991000119107 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 160968000 (http://snomed.info/sct) | Condition.code.coding[0]=160968000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 224299000 (http://snomed.info/sct) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 423315002 (http://snomed.info/sct) | Condition.code.coding[0]=423315002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 160904001 (http://snomed.info/sct) | Condition.code.coding[0]=160904001 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code | 422650009 (http://snomed.info/sct) | Condition.code.coding[0]=422650009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 665078 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=665078 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 1870230 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=1870230 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 978950 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=978950 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 89204-2 (http://loinc.org) | Observation.code.coding[0]=89204-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 89204-2 (http://loinc.org) | Observation.code.coding[0]=89204-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | address | 384 Graham Station Apt 70 | {'line': ['384 Graham Station Apt 70'], 'city': 'Newton', 'state': 'MA', 'postalCode': '02462'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | birthDate | 2006-11-25 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | gender | female | female | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | identifier[mrn] | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | identifier[ssn] | 999-78-3740 | 999-78-3740 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | name | Schuppe920, ['Alyssa971', 'Roxane435'] | {'family': 'Schuppe920', 'given': ['Alyssa971', 'Roxane435']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code | 232353008 (http://snomed.info/sct) | Condition.code.coding[0]=232353008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | medicationCodeableConcept | 997488 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=997488 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | medicationCodeableConcept | 1870230 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=1870230 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6206-7 (http://loinc.org) | Observation.code.coding[0]=6206-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6273-7 (http://loinc.org) | Observation.code.coding[0]=6273-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6082-2 (http://loinc.org) | Observation.code.coding[0]=6082-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6246-3 (http://loinc.org) | Observation.code.coding[0]=6246-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6276-0 (http://loinc.org) | Observation.code.coding[0]=6276-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6106-9 (http://loinc.org) | Observation.code.coding[0]=6106-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6248-9 (http://loinc.org) | Observation.code.coding[0]=6248-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 7258-7 (http://loinc.org) | Observation.code.coding[0]=7258-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6189-5 (http://loinc.org) | Observation.code.coding[0]=6189-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6085-5 (http://loinc.org) | Observation.code.coding[0]=6085-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6833-8 (http://loinc.org) | Observation.code.coding[0]=6833-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6095-4 (http://loinc.org) | Observation.code.coding[0]=6095-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6075-6 (http://loinc.org) | Observation.code.coding[0]=6075-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6844-5 (http://loinc.org) | Observation.code.coding[0]=6844-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code | 6158-0 (http://loinc.org) | Observation.code.coding[0]=6158-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | address | 941 Goldner Ranch | {'line': ['941 Goldner Ranch'], 'city': 'Woburn', 'state': 'MA', 'postalCode': '01890'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | birthDate | 2020-04-21 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | gender | female | female | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | identifier[mrn] | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | identifier[ssn] | 999-23-4364 | 999-23-4364 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | name | Chavarría957, ['Amalia471', 'Rosalia943'] | {'family': 'Chavarría957', 'given': ['Amalia471', 'Rosalia943']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 473461003 (http://snomed.info/sct) | Condition.code.coding[0]=473461003 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 162864005 (http://snomed.info/sct) | Condition.code.coding[0]=162864005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 161744009 (http://snomed.info/sct) | Condition.code.coding[0]=161744009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 414545008 (http://snomed.info/sct) | Condition.code.coding[0]=414545008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 274531002 (http://snomed.info/sct) | Condition.code.coding[0]=274531002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 741062008 (http://snomed.info/sct) | Condition.code.coding[0]=741062008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 73438004 (http://snomed.info/sct) | Condition.code.coding[0]=73438004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | IMP | IMP | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 2001499 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=2001499 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 59460-6 (http://loinc.org) | Observation.code.coding[0]=59460-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | address | 204 Tillman Estate Apt 98 | {'line': ['204 Tillman Estate Apt 98'], 'city': 'East Dennis', 'state': 'MA', 'postalCode': '02641'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | birthDate | 1956-10-31 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | gender | female | female | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | identifier[mrn] | 1c1bfe1d-299d-eab4-8f92-3862a169086e | 1c1bfe1d-299d-eab4-8f92-3862a169086e | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | identifier[ssn] | 999-65-5993 | 999-65-5993 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | name | Homenick806, ['Amber507', 'Isa815'] | {'family': 'Homenick806', 'given': ['Amber507', 'Isa815']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 105531004 (http://snomed.info/sct) | Condition.code.coding[0]=105531004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 224299000 (http://snomed.info/sct) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 162864005 (http://snomed.info/sct) | Condition.code.coding[0]=162864005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 266948004 (http://snomed.info/sct) | Condition.code.coding[0]=266948004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 59621000 (http://snomed.info/sct) | Condition.code.coding[0]=59621000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 80967001 (http://snomed.info/sct) | Condition.code.coding[0]=80967001 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 68496003 (http://snomed.info/sct) | Condition.code.coding[0]=68496003 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 741062008 (http://snomed.info/sct) | Condition.code.coding[0]=741062008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 1086001000119108 (http://snomed.info/sct) | Condition.code.coding[0]=1086001000119108 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 73438004 (http://snomed.info/sct) | Condition.code.coding[0]=73438004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 424393004 (http://snomed.info/sct) | Condition.code.coding[0]=424393004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 195662009 (http://snomed.info/sct) | Condition.code.coding[0]=195662009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | IMP | IMP | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8310-5 (http://loinc.org) | Observation.code.coding[0]=8310-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Patient | address | 580 Kihn Pathway | {'line': ['580 Kihn Pathway'], 'city': 'Wilbraham', 'state': 'MA', 'postalCode': '01095'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Patient | birthDate | 1971-04-20 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Patient | gender | male | male | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Patient | identifier[mrn] | adad1a91-8f04-66f2-733a-85e71ca30aac | adad1a91-8f04-66f2-733a-85e71ca30aac | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Patient | identifier[ssn] | 999-17-4768 | 999-17-4768 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Patient | name | Hartmann983, ['Arnold338', 'Andrea7'] | {'family': 'Hartmann983', 'given': ['Arnold338', 'Andrea7']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Encounter | class | I | I | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Patient | address | 287 Johnson Loaf Unit 75 | {'line': ['287 Johnson Loaf Unit 75'], 'city': 'Worcester', 'state': 'MA', 'postalCode': '01545'} | field_rename:address | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Patient | birthDate | 19740204 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Patient | identifier[mrn] | 1984dc2c-3b9b-3612-1299-e543df7b3300 | 1984dc2c-3b9b-3612-1299-e543df7b3300 | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Patient | identifier[ssn] | 999-65-9793 | 999-65-9793 | field_rename:ssn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_adt_a01.hl7) | Patient | name | Hudson301, ['Alvaro283', 'Nathan164'] | {'family': 'Hudson301', 'given': ['Alvaro283', 'Nathan164']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Observation | code | 4548-4 (LN) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Observation | status | F | final | lookup_table:hl7v2_obx11_result_status | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Patient | birthDate | 19740204 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Patient | identifier[mrn] | 1984dc2c-3b9b-3612-1299-e543df7b3300 | 1984dc2c-3b9b-3612-1299-e543df7b3300 | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Patient | name | Hudson301, ['Alvaro283'] | {'family': 'Hudson301', 'given': ['Alvaro283']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_adt_a01.hl7) | Encounter | class | I | I | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_adt_a01.hl7) | Patient | address | 384 Graham Station Apt 70 | {'line': ['384 Graham Station Apt 70'], 'city': 'Newton', 'state': 'MA', 'postalCode': '02462'} | field_rename:address | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_adt_a01.hl7) | Patient | birthDate | 20061125 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_adt_a01.hl7) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_adt_a01.hl7) | Patient | identifier[mrn] | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_adt_a01.hl7) | Patient | name | Schuppe920, ['Alyssa971', 'Roxane435'] | {'family': 'Schuppe920', 'given': ['Alyssa971', 'Roxane435']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Observation | code | 8302-2 (LN) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Observation | status | F | final | lookup_table:hl7v2_obx11_result_status | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Patient | birthDate | 20061125 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Patient | identifier[mrn] | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Patient | name | Schuppe920, ['Alyssa971'] | {'family': 'Schuppe920', 'given': ['Alyssa971']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Encounter | class | I | I | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Patient | address | 941 Goldner Ranch | {'line': ['941 Goldner Ranch'], 'city': 'Woburn', 'state': 'MA', 'postalCode': '01890'} | field_rename:address | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Patient | birthDate | 20200421 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Patient | identifier[mrn] | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Patient | identifier[ssn] | 999-23-4364 | 999-23-4364 | field_rename:ssn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_adt_a01.hl7) | Patient | name | Chavarria957, ['Amalia471', 'Rosalia943'] | {'family': 'Chavarria957', 'given': ['Amalia471', 'Rosalia943']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Observation | code | 8302-2 (LN) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Observation | status | F | final | lookup_table:hl7v2_obx11_result_status | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Patient | birthDate | 20200421 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Patient | identifier[mrn] | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Patient | name | Chavarria957, ['Amalia471'] | {'family': 'Chavarria957', 'given': ['Amalia471']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Encounter | class | I | I | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Patient | address | 204 Tillman Estate Apt 98 | {'line': ['204 Tillman Estate Apt 98'], 'city': 'East Dennis', 'state': 'MA', 'postalCode': '02641'} | field_rename:address | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Patient | birthDate | 19561031000000-0500 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Patient | identifier[mrn] | 1c1bfe1d-299d-eab4-8f92-3862a169086e | 1c1bfe1d-299d-eab4-8f92-3862a169086e | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Patient | identifier[ssn] | 999-65-5993 | 999-65-5993 | field_rename:ssn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7) | Patient | name | Homenick806, ['Amber507', 'Isa815'] | {'family': 'Homenick806', 'given': ['Amber507', 'Isa815']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Observation | code | 8302-2 (LN) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Observation | status | F | final | lookup_table:hl7v2_obx11_result_status | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Patient | birthDate | 19561031000000-0500 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Patient | identifier[mrn] | 1c1bfe1d-299d-eab4-8f92-3862a169086e | 1c1bfe1d-299d-eab4-8f92-3862a169086e | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Patient | name | Homenick806, ['Amber507'] | {'family': 'Homenick806', 'given': ['Amber507']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Encounter | class | I | I | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Patient | address | 580 Kihn Pathway | {'line': ['580 Kihn Pathway'], 'city': 'Wilbraham', 'state': 'MA', 'postalCode': '01095'} | field_rename:address | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Patient | birthDate | 19710420 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Patient | identifier[mrn] | adad1a91-8f04-66f2-733a-85e71ca30aac | adad1a91-8f04-66f2-733a-85e71ca30aac | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Patient | identifier[ssn] | 999-17-4768 | 999-17-4768 | field_rename:ssn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_adt_a01.hl7) | Patient | name | Hartmann983, ['Arnold338', 'Andrea7'] | {'family': 'Hartmann983', 'given': ['Arnold338', 'Andrea7']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Observation | code | 8302-2 (LN) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Observation | status | F | final | lookup_table:hl7v2_obx11_result_status | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Patient | birthDate | 19710420 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Patient | identifier[mrn] | adad1a91-8f04-66f2-733a-85e71ca30aac | adad1a91-8f04-66f2-733a-85e71ca30aac | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Patient | name | Hartmann983, ['Arnold338'] | {'family': 'Hartmann983', 'given': ['Arnold338']} | field_rename:name | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | MedicationRequest | medicationCodeableConcept | 314076 (RXNORM) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | MedicationRequest | status | (absent) | completed | inferred:dispense_event_implies_completed | 0.7 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | Patient | birthDate | 19710420 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | Patient | identifier[mrn] | adad1a91-8f04-66f2-733a-85e71ca30aac | adad1a91-8f04-66f2-733a-85e71ca30aac | field_rename:mrn->Patient.identifier | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | Patient | name | Hartmann983, ['Arnold338'] | {'family': 'Hartmann983', 'given': ['Arnold338']} | field_rename:name | 1.0 |

## Terminology Harmonization

| Source | Resource | Field | Original | Harmonized | Rule | Confidence |
|---|---|---|---|---|---|---|
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://hl7.org/fhir/sid/icd-10 | http://hl7.org/fhir/sid/icd-10 | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | MedicationRequest | code.system | RXNORM | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |

## Unit & Value Harmonization

| Source | Resource | Field | Original | Harmonized | Rule | Confidence |
|---|---|---|---|---|---|---|
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 5.81 % | 5.81 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 77.0 /min | 77.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 71.43 mg/dL | 71.43 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 17.15 mg/dL | 17.15 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.26 mg/dL | 1.26 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 8.6 mg/dL | 8.6 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 139.77 mmol/L | 139.77 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.02 mmol/L | 4.02 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 106.82 mmol/L | 106.82 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 23.97 mmol/L | 23.97 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 6.19 % | 6.19 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 68.0 /min | 68.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 88.57 mg/dL | 88.57 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 12.74 mg/dL | 12.74 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.37 mg/dL | 1.37 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 10.01 mg/dL | 10.01 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 139.71 mmol/L | 139.71 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.11 mmol/L | 4.11 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 106.79 mmol/L | 106.79 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 27.04 mmol/L | 27.04 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 161.47 mg/dL | 161.47 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 142.9 mg/dL | 142.9 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 70.2 mg/dL | 70.2 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 62.69 mg/dL | 62.69 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 8.1538 10*3/uL | 8.1538 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.5581 10*6/uL | 4.5581 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 15.272 g/dL | 15.272 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 41.245 % | 41.245 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 85.539 fL | 85.539 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 30.48 pg | 30.48 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 34.655 g/dL | 34.655 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 44.607 fL | 44.607 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 264.81 10*3/uL | 264.81 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 301.99 fL | 301.99 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 10.924 fL | 10.924 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 5.0 {score} | 5.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 6.25 % | 6.25 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 66.0 /min | 66.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 79.49 mg/dL | 79.49 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 18.44 mg/dL | 18.44 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.24 mg/dL | 1.24 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 9.73 mg/dL | 9.73 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 139.97 mmol/L | 139.97 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.77 mmol/L | 4.77 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 104.04 mmol/L | 104.04 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 21.93 mmol/L | 21.93 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 37.764 Cel | 37.764 Cel | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 6.39 % | 6.39 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 72.0 /min | 72.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 88.49 mg/dL | 88.49 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 17.04 mg/dL | 17.04 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.23 mg/dL | 1.23 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 9.52 mg/dL | 9.52 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 139.81 mmol/L | 139.81 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.95 mmol/L | 4.95 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 102.84 mmol/L | 102.84 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 26.2 mmol/L | 26.2 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 5.89 % | 5.89 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 97.9 kg | 97.9 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 31.03 kg/m2 | 31.03 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 86.0 /min | 86.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 92.12 mg/dL | 92.12 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 13.61 mg/dL | 13.61 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.21 mg/dL | 1.21 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 9.3 mg/dL | 9.3 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 137.76 mmol/L | 137.76 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 3.8 mmol/L | 3.8 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 109.27 mmol/L | 109.27 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 21.41 mmol/L | 21.41 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 69.6 mg/dL | 69.6 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 15.86 mg/dL | 15.86 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.5245 mg/dL | 1.5245 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 9.16 mg/dL | 9.16 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 140.94 mmol/L | 140.94 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.69 mmol/L | 4.69 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 105.27 mmol/L | 105.27 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 22.57 mmol/L | 22.57 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 127.32 mL/min/{1.73_m2} | 127.32 mL/min/{1.73_m2} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.91253 mg/dL | 0.91253 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.54708 mg/dL | 0.54708 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 13.233 mg/dL | 13.233 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0085 {nominal} | 1.0085 {nominal} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 6.6984 pH | 6.6984 pH | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 75.118 mg/dL | 75.118 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 5.9 % | 5.9 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 93.2 kg | 93.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 29.54 kg/m2 | 29.54 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 94.0 /min | 94.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 69.6 mg/dL | 69.6 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 15.86 mg/dL | 15.86 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.67 mg/dL | 1.67 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 9.16 mg/dL | 9.16 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 140.94 mmol/L | 140.94 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.69 mmol/L | 4.69 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 105.27 mmol/L | 105.27 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 22.57 mmol/L | 22.57 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 13.0 {score} | 13.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 87.13 mg/dL | 87.13 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.97 mg/dL | 14.97 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.7942 mg/dL | 1.7942 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 8.99 mg/dL | 8.99 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 142.37 mmol/L | 142.37 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.73 mmol/L | 4.73 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 105.35 mmol/L | 105.35 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 28.59 mmol/L | 28.59 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 149.41 mL/min/{1.73_m2} | 149.41 mL/min/{1.73_m2} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 2.1639 mg/dL | 2.1639 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.53442 mg/dL | 0.53442 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.592 mg/dL | 14.592 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0132 {nominal} | 1.0132 {nominal} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 5.3013 pH | 5.3013 pH | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 113.54 mg/dL | 113.54 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 3.05 % | 3.05 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 90.5 kg | 90.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 28.71 kg/m2 | 28.71 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 63.0 /min | 63.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 87.13 mg/dL | 87.13 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 14.97 mg/dL | 14.97 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.41 mg/dL | 1.41 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 8.99 mg/dL | 8.99 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 142.37 mmol/L | 142.37 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 4.73 mmol/L | 4.73 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 105.35 mmol/L | 105.35 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 28.59 mmol/L | 28.59 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 148.56 mg/dL | 148.56 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 133.5 mg/dL | 133.5 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 70.34 mg/dL | 70.34 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 51.52 mg/dL | 51.52 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 166.0 cm | 166.0 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 4.0 {score} | 4.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 60.0 kg | 60.0 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 21.8 kg/m2 | 21.8 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 70.286 % | 70.286 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 69.0 /min | 69.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 166.6 cm | 166.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 64.5 kg | 64.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 23.24 kg/m2 | 23.24 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 77.038 % | 77.038 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 93.0 /min | 93.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 8.9275 10*3/uL | 8.9275 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 5.3132 10*6/uL | 5.3132 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 12.362 g/dL | 12.362 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 49.276 % | 49.276 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 82.058 fL | 82.058 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 30.522 pg | 30.522 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 33.508 g/dL | 33.508 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 42.194 fL | 42.194 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 185.69 10*3/uL | 185.69 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 517.84 fL | 517.84 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 9.7151 fL | 9.7151 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 166.9 cm | 166.9 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 63.1 kg | 63.1 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 22.64 kg/m2 | 22.64 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 68.631 % | 68.631 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 81.0 /min | 81.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 167.1 cm | 167.1 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 62.8 kg | 62.8 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 22.5 kg/m2 | 22.5 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 63.677 % | 63.677 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 88.0 /min | 88.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 167.2 cm | 167.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 71.7 kg | 71.7 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 25.65 kg/m2 | 25.65 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 83.002 % | 83.002 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 75.0 /min | 75.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 84.2 cm | 84.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 13.2 kg | 13.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.366 % | 94.366 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 48.55 cm | 48.55 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 90.0 /min | 90.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 90.2 cm | 90.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 14.6 kg | 14.6 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 92.65 % | 92.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 49.61 cm | 49.61 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 72.0 /min | 72.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.9 cm | 94.9 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 15.8 kg | 15.8 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 89.961 % | 89.961 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 50.4 cm | 50.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 17.61 kg/m2 | 17.61 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 85.392 % | 85.392 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 79.0 /min | 79.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 99.2 cm | 99.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 16.6 kg | 16.6 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 84.557 % | 84.557 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 51.01 cm | 51.01 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 16.83 kg/m2 | 16.83 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 78.619 % | 78.619 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 80.0 /min | 80.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 103.0 cm | 103.0 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 17.2 kg | 17.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 79.852 % | 79.852 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 51.06 cm | 51.06 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 16.25 kg/m2 | 16.25 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 71.539 % | 71.539 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 77.0 /min | 77.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 106.7 cm | 106.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 18.2 kg | 18.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 79.852 % | 79.852 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 51.06 cm | 51.06 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 16.02 kg/m2 | 16.02 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 70.16 % | 70.16 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 71.0 /min | 71.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 114.3 cm | 114.3 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 21.4 kg | 21.4 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 16.41 kg/m2 | 16.41 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 79.875 % | 79.875 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 99.0 /min | 99.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 121.9 cm | 121.9 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 25.0 kg | 25.0 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 16.78 kg/m2 | 16.78 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 81.852 % | 81.852 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 99.0 /min | 99.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 9.9078 10*3/uL | 9.9078 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 4.0932 10*6/uL | 4.0932 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 13.051 g/dL | 13.051 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 44.117 % | 44.117 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 84.843 fL | 84.843 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 29.084 pg | 29.084 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 35.839 g/dL | 35.839 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 45.932 fL | 45.932 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 183.61 10*3/uL | 183.61 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 316.64 fL | 316.64 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 12.147 fL | 12.147 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.027036 kU/L | 0.027036 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.29986 kU/L | 0.29986 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.11168 kU/L | 0.11168 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.21993 kU/L | 0.21993 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.054537 kU/L | 0.054537 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.15471 kU/L | 0.15471 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.29853 kU/L | 0.29853 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.045406 kU/L | 0.045406 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.3011 kU/L | 0.3011 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.1349 kU/L | 0.1349 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.33323 kU/L | 0.33323 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.1867 kU/L | 0.1867 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.25043 kU/L | 0.25043 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.10455 kU/L | 0.10455 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Observation | valueQuantity.unit | 0.26392 kU/L | 0.26392 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 71.0 /min | 71.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 90.0 /min | 90.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 11.0 {score} | 11.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 90.0 {#} | 90.0 {#} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 94.0 /min | 94.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 185.07 mg/dL | 185.07 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 143.85 mg/dL | 143.85 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 122.15 mg/dL | 122.15 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 34.14 mg/dL | 34.14 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 7.2921 10*3/uL | 7.2921 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 4.8758 10*6/uL | 4.8758 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 12.96 g/dL | 12.96 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 35.147 % | 35.147 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 91.807 fL | 91.807 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 32.52 pg | 32.52 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 34.267 g/dL | 34.267 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 45.361 fL | 45.361 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 351.2 10*3/uL | 351.2 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 270.48 fL | 270.48 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 9.6119 fL | 9.6119 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 4.0 {score} | 4.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 82.0 /min | 82.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 98.0 /min | 98.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 97.5 kg | 97.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 29.64 kg/m2 | 29.64 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 73.0 /min | 73.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 5.7653 10*3/uL | 5.7653 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 5.1784 10*6/uL | 5.1784 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 14.807 g/dL | 14.807 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 48.655 % | 48.655 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 90.545 fL | 90.545 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 32.992 pg | 32.992 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 34.37 g/dL | 34.37 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 42.698 fL | 42.698 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 351.37 10*3/uL | 351.37 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 289.45 fL | 289.45 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 11.651 fL | 11.651 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 99.0 kg | 99.0 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 30.08 kg/m2 | 30.08 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 89.0 /min | 89.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 191.72 mg/dL | 191.72 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 109.19 mg/dL | 109.19 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 118.07 mg/dL | 118.07 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 51.81 mg/dL | 51.81 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 90.4 kg | 90.4 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 27.47 kg/m2 | 27.47 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 64.0 /min | 64.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 92.8 kg | 92.8 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 28.19 kg/m2 | 28.19 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 71.0 /min | 71.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 93.6 kg | 93.6 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 28.43 kg/m2 | 28.43 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 76.0 /min | 76.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 37.593 Cel | 37.593 Cel | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 95.1 kg | 95.1 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 28.9 kg/m2 | 28.9 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 89.0 /min | 89.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 147.74 mg/dL | 147.74 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 146.46 mg/dL | 146.46 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 54.19 mg/dL | 54.19 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 64.25 mg/dL | 64.25 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Observation | valueQuantity.unit | 5.81 % | 5.81 % | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Observation | valueQuantity.unit | 166.0 cm | 166.0 cm | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Observation | valueQuantity.unit | 84.2 cm | 84.2 cm | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |

## Conflict & Duplicate Resolution

| Source | Resource | Field | Original | Harmonized | Rule | Confidence |
|---|---|---|---|---|---|---|
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | MedicationRequest | status | completed (authored 2021-06-21) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | MedicationRequest | status | active | active | consistent_across_sources | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | MedicationRequest | status | active | active | consistent_across_sources | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | MedicationRequest | status | active | active | consistent_across_sources | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | MedicationRequest | status | completed (authored 2021-06-01) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2026-02-09T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2021-06-21T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2022-06-27T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2023-07-03T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2023-10-23T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2024-07-08T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2025-07-14T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed (authored 2026-02-09T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/1557 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | MedicationRequest | status | completed | completed | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active | active | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2020-12-26T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2022-01-01T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2023-01-07T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2024-01-13T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2025-01-18T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2020-12-26T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2022-01-01T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2023-01-07T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2024-01-13T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed (authored 2025-01-18T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2043 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | MedicationRequest | status | completed | completed | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | MedicationRequest | status | active | active | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2021-07-07T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2021-09-15T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2022-09-21T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2023-09-27T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2024-10-02T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2021-07-07T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2021-09-15T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2022-09-21T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2023-09-27T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | MedicationRequest | status | completed (authored 2024-10-02T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#Patient/2406 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2021-06-01T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2022-06-07T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2023-06-13T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2024-06-18T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2025-06-24T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2025-10-28T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | completed (authored 2025-11-04T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2669) | MedicationRequest | status | active (authored 2026-06-30T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | MedicationRequest | status | active,completed | completed | most_recent_source_wins | 1.0 |
