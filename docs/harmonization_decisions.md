# Harmonization Decisions

Generated 2026-08-29T02:36:03.058108+00:00 by src/harmonization/harmonization_log.py from the committed fixture set -- not hand-written. Every row here is one logged transform: what the source said, what it was harmonized to, and the rule that decided it. Nothing in this pipeline changes a value silently.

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
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | address | 287 Johnson Loaf Unit 75 | {'line': ['287 Johnson Loaf Unit 75'], 'city': 'Worcester', 'state': 'MA', 'postalCode': '01545'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | birthDate | 19740204 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | identifier[mrn] | 1984dc2c-3b9b-3612-1299-e543df7b3300 | 1984dc2c-3b9b-3612-1299-e543df7b3300 | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml) | Patient | name | Hudson301, ['Alvaro283'] | {'family': 'Hudson301', 'given': ['Alvaro283']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#Condition[0]) | Condition | code | 224299000 (SNOMED CT) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#Encounter[0]) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#MedicationRequest[0]) | MedicationRequest | medicationCodeableConcept | 314076 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#MedicationRequest[0]) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | address | 384 Graham Station Apt 70 | {'line': ['384 Graham Station Apt 70'], 'city': 'Newton', 'state': 'MA', 'postalCode': '02462'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | birthDate | 20061125 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | identifier[mrn] | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml) | Patient | name | Schuppe920, ['Alyssa971'] | {'family': 'Schuppe920', 'given': ['Alyssa971']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#Condition[0]) | Condition | code | 446096008 (SNOMED CT) | Condition.code.coding[0]=446096008 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#Encounter[0]) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#MedicationRequest[0]) | MedicationRequest | medicationCodeableConcept | 665078 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=665078 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#MedicationRequest[0]) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | address | 941 Goldner Ranch | {'line': ['941 Goldner Ranch'], 'city': 'Woburn', 'state': 'MA', 'postalCode': '01890'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | birthDate | 20200421 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | identifier[mrn] | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | identifier[ssn] | 999-23-4364 | 999-23-4364 | field_rename:ssn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml) | Patient | name | Chavarría957, ['Amalia471'] | {'family': 'Chavarría957', 'given': ['Amalia471']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#Condition[0]) | Condition | code | 314529007 (SNOMED CT) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#Encounter[0]) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#MedicationRequest[0]) | MedicationRequest | medicationCodeableConcept | 997488 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=997488 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#MedicationRequest[0]) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | address | 204 Tillman Estate Apt 98 | {'line': ['204 Tillman Estate Apt 98'], 'city': 'East Dennis', 'state': 'MA', 'postalCode': '02641'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | birthDate | 19561031 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | gender | F | female | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | identifier[mrn] | 1c1bfe1d-299d-eab4-8f92-3862a169086e | 1c1bfe1d-299d-eab4-8f92-3862a169086e | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | identifier[ssn] | 999-65-5993 | 999-65-5993 | field_rename:ssn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml) | Patient | name | Homenick806, ['Amber507'] | {'family': 'Homenick806', 'given': ['Amber507']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#Condition[0]) | Condition | code | 473461003 (SNOMED CT) | Condition.code.coding[0]=473461003 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#Encounter[0]) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#MedicationRequest[0]) | MedicationRequest | medicationCodeableConcept | 2001499 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=2001499 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#MedicationRequest[0]) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | address | 580 Kihn Pathway | {'line': ['580 Kihn Pathway'], 'city': 'Wilbraham', 'state': 'MA', 'postalCode': '01095'} | field_rename:address | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | birthDate | 19710420 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | gender | M | male | lookup_table:hl7v2_admin_sex | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | identifier[mrn] | adad1a91-8f04-66f2-733a-85e71ca30aac | adad1a91-8f04-66f2-733a-85e71ca30aac | field_rename:mrn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | identifier[ssn] | 999-17-4768 | 999-17-4768 | field_rename:ssn->Patient.identifier | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml) | Patient | name | Hartmann983, ['Arnold338'] | {'family': 'Hartmann983', 'given': ['Arnold338']} | field_rename:name | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#Condition[0]) | Condition | code | 105531004 (SNOMED CT) | Condition.code.coding[0]=105531004 | field_rename:code->Condition.code | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#Encounter[0]) | Encounter | class | Encounter for check up | Encounter for check up | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#MedicationRequest[0]) | MedicationRequest | medicationCodeableConcept | 314076 (RxNorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#MedicationRequest[0]) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1559) | Condition | code | 224299000 (http://snomed.info/sct) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1562) | Condition | code | 162864005 (http://snomed.info/sct) | Condition.code.coding[0]=162864005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1565) | Condition | code | 40055000 (http://snomed.info/sct) | Condition.code.coding[0]=40055000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1569) | Condition | code | 39898005 (http://snomed.info/sct) | Condition.code.coding[0]=39898005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1572) | Condition | code | 78275009 (http://snomed.info/sct) | Condition.code.coding[0]=78275009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1585) | Condition | code | 714628002 (http://snomed.info/sct) | Condition.code.coding[0]=714628002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1596) | Condition | code | 59621000 (http://snomed.info/sct) | Condition.code.coding[0]=59621000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1606) | Condition | code | 271737000 (http://snomed.info/sct) | Condition.code.coding[0]=271737000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1614) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1621) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1628) | Condition | code | 237602007 (http://snomed.info/sct) | Condition.code.coding[0]=237602007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1637) | Condition | code | D21.9 (http://hl7.org/fhir/sid/icd-10) | Condition.code.coding[0]=D21.9 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1640) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1649) | Condition | code | 423315002 (http://snomed.info/sct) | Condition.code.coding[0]=423315002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1688) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1689) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1690) | Condition | code | 10939881000119105 (http://snomed.info/sct) | Condition.code.coding[0]=10939881000119105 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1754) | Condition | code | 266948004 (http://snomed.info/sct) | Condition.code.coding[0]=266948004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1797) | Condition | code | 195662009 (http://snomed.info/sct) | Condition.code.coding[0]=195662009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1808) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1843) | Condition | code | 444814009 (http://snomed.info/sct) | Condition.code.coding[0]=444814009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1847) | Condition | code | 160904001 (http://snomed.info/sct) | Condition.code.coding[0]=160904001 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1848) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1890) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1891) | Condition | code | 431855005 (http://snomed.info/sct) | Condition.code.coding[0]=431855005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1892) | Condition | code | 127013003 (http://snomed.info/sct) | Condition.code.coding[0]=127013003 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1966) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1967) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1968) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2061) | Condition | code | 446096008 (http://snomed.info/sct) | Condition.code.coding[0]=446096008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2064) | Condition | code | 233678006 (http://snomed.info/sct) | Condition.code.coding[0]=233678006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2069) | Condition | code | 5689008 (http://snomed.info/sct) | Condition.code.coding[0]=5689008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2072) | Condition | code | 1085991000119107 (http://snomed.info/sct) | Condition.code.coding[0]=1085991000119107 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2079) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2100) | Condition | code | 160968000 (http://snomed.info/sct) | Condition.code.coding[0]=160968000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2101) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2168) | Condition | code | 224299000 (http://snomed.info/sct) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2169) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2170) | Condition | code | 423315002 (http://snomed.info/sct) | Condition.code.coding[0]=423315002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2171) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2196) | Condition | code | 160904001 (http://snomed.info/sct) | Condition.code.coding[0]=160904001 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2197) | Condition | code | 422650009 (http://snomed.info/sct) | Condition.code.coding[0]=422650009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2234) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2294) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2314) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2335) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2353) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2379) | Condition | code | 232353008 (http://snomed.info/sct) | Condition.code.coding[0]=232353008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2412) | Condition | code | 473461003 (http://snomed.info/sct) | Condition.code.coding[0]=473461003 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2415) | Condition | code | 162864005 (http://snomed.info/sct) | Condition.code.coding[0]=162864005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2425) | Condition | code | 161744009 (http://snomed.info/sct) | Condition.code.coding[0]=161744009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2428) | Condition | code | 414545008 (http://snomed.info/sct) | Condition.code.coding[0]=414545008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2431) | Condition | code | 274531002 (http://snomed.info/sct) | Condition.code.coding[0]=274531002 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2434) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2437) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2444) | Condition | code | 741062008 (http://snomed.info/sct) | Condition.code.coding[0]=741062008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2445) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2534) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2535) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2536) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2537) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2565) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2609) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2610) | Condition | code | 73438004 (http://snomed.info/sct) | Condition.code.coding[0]=73438004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2640) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2641) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2642) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2671) | Condition | code | 105531004 (http://snomed.info/sct) | Condition.code.coding[0]=105531004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2672) | Condition | code | 224299000 (http://snomed.info/sct) | Condition.code.coding[0]=224299000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2675) | Condition | code | 162864005 (http://snomed.info/sct) | Condition.code.coding[0]=162864005 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2678) | Condition | code | 266948004 (http://snomed.info/sct) | Condition.code.coding[0]=266948004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2681) | Condition | code | 59621000 (http://snomed.info/sct) | Condition.code.coding[0]=59621000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2686) | Condition | code | 80967001 (http://snomed.info/sct) | Condition.code.coding[0]=80967001 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2689) | Condition | code | 68496003 (http://snomed.info/sct) | Condition.code.coding[0]=68496003 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2692) | Condition | code | 741062008 (http://snomed.info/sct) | Condition.code.coding[0]=741062008 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2699) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2700) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2701) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2702) | Condition | code | 706893006 (http://snomed.info/sct) | Condition.code.coding[0]=706893006 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2747) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2748) | Condition | code | 66383009 (http://snomed.info/sct) | Condition.code.coding[0]=66383009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2780) | Condition | code | 1086001000119108 (http://snomed.info/sct) | Condition.code.coding[0]=1086001000119108 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2800) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2801) | Condition | code | 73595000 (http://snomed.info/sct) | Condition.code.coding[0]=73595000 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2825) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2826) | Condition | code | 73438004 (http://snomed.info/sct) | Condition.code.coding[0]=73438004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2827) | Condition | code | 424393004 (http://snomed.info/sct) | Condition.code.coding[0]=424393004 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2852) | Condition | code | 314529007 (http://snomed.info/sct) | Condition.code.coding[0]=314529007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2859) | Condition | code | 195662009 (http://snomed.info/sct) | Condition.code.coding[0]=195662009 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2863) | Condition | code | 160903007 (http://snomed.info/sct) | Condition.code.coding[0]=160903007 | field_rename:code->Condition.code | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1558) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1561) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1564) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1568) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1571) | Encounter | class | IMP | IMP | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1584) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1595) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1605) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1613) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1620) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1627) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1636) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1639) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1648) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1684) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1687) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1750) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1753) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1796) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1801) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1804) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1807) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1842) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1846) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1886) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1889) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/1965) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2044) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2048) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2060) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2063) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2068) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2071) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2074) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2078) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2099) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2136) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2139) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2142) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2164) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2167) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2195) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2228) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2233) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2236) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2249) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2262) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2277) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2293) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2310) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2313) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2331) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2334) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2352) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2378) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2382) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2407) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2411) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2414) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2417) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2421) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2424) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2427) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2430) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2433) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2436) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2439) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2443) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2471) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2474) | Encounter | class | IMP | IMP | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2533) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2561) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2564) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2606) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2608) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2637) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2639) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2670) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2674) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2677) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2680) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2685) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2688) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2691) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2695) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2698) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2743) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2746) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2775) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2779) | Encounter | class | IMP | IMP | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2784) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2799) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2824) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2851) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2855) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2858) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2862) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#Encounter/2890) | Encounter | class | AMB | AMB | field_rename:class_or_type_raw->Encounter.class | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1646) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1646) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1679) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1679) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1741) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1741) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1790) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1790) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1837) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1837) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1844) | MedicationRequest | medicationCodeableConcept | 562251 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=562251 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1844) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1879) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1879) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1954) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1954) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1955) | MedicationRequest | medicationCodeableConcept | 106892 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=106892 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1955) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2032) | MedicationRequest | medicationCodeableConcept | 106892 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=106892 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2032) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2033) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2033) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2057) | MedicationRequest | medicationCodeableConcept | 665078 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=665078 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2057) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2058) | MedicationRequest | medicationCodeableConcept | 1870230 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=1870230 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2058) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2075) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2075) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2076) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2076) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2094) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2094) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2095) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2095) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2129) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2129) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2130) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2130) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2140) | MedicationRequest | medicationCodeableConcept | 978950 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=978950 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2140) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2159) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2159) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2160) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2160) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2189) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2189) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2190) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2190) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2220) | MedicationRequest | medicationCodeableConcept | 351109 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=351109 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2220) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2221) | MedicationRequest | medicationCodeableConcept | 745752 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=745752 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2221) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2380) | MedicationRequest | medicationCodeableConcept | 997488 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=997488 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2380) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2401) | MedicationRequest | medicationCodeableConcept | 1870230 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=1870230 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2401) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2422) | MedicationRequest | medicationCodeableConcept | 2001499 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=2001499 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2422) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2440) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2440) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2441) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2441) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2465) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2465) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2466) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2466) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2554) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2554) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2555) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2555) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2597) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2597) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2598) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2598) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2630) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2630) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2631) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2631) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2661) | MedicationRequest | medicationCodeableConcept | 895996 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=895996 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2661) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2662) | MedicationRequest | medicationCodeableConcept | 630208 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=630208 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2662) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2693) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2693) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2734) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2734) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2769) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2769) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2796) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2796) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2819) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2819) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2846) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2846) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2853) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2853) | MedicationRequest | status | completed | completed | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2885) | MedicationRequest | medicationCodeableConcept | 314076 (http://www.nlm.nih.gov/research/umls/rxnorm) | MedicationRequest.medicationCodeableConcept.coding[0]=314076 | field_rename:code->MedicationRequest.medicationCodeableConcept | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2885) | MedicationRequest | status | active | active | passthrough:status_raw | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1650) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1650) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1651) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1651) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1652) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1652) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1653) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1653) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1654) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1654) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1656) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1656) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1657) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1657) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1658) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1658) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1659) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1659) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1660) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1660) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1661) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1661) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1662) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1662) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1663) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1663) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1664) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1664) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1665) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1665) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1668) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1668) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1691) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1691) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1692) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1692) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1693) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1693) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1694) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1694) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1695) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1695) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1697) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1697) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1698) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1698) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1699) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1699) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1700) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1700) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1701) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1701) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1702) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1702) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1703) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1703) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1704) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1704) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1705) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1705) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1706) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1706) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1707) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1707) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1708) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1708) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1709) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1709) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1710) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1710) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1711) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1711) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1712) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1712) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1713) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1713) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1714) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1714) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1715) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1715) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1716) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1716) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1717) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1717) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1718) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1718) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1719) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1719) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1720) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1720) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1721) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1721) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1724) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1724) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1725) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1725) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1726) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1726) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1755) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1755) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1756) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1756) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1757) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1757) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1758) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1758) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1759) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1759) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1761) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1761) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1762) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1762) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1763) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1763) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1764) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1764) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1765) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1765) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1766) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1766) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1767) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1767) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1768) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1768) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1769) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1769) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1770) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1770) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1773) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1773) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1774) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1774) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1798) | Observation | code | 8310-5 (http://loinc.org) | Observation.code.coding[0]=8310-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1798) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1809) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1809) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1810) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1810) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1811) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1811) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1812) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1812) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1813) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1813) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1815) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1815) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1816) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1816) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1817) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1817) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1818) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1818) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1819) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1819) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1820) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1820) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1821) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1821) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1822) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1822) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1823) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1823) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1824) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1824) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1827) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1827) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1849) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1849) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1850) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1850) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1851) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1851) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1852) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1852) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1853) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1853) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1855) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1855) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1856) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1856) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1857) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1857) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1858) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1858) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1859) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1859) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1860) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1860) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1861) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1861) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1862) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1862) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1863) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1863) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1864) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1864) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1867) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1867) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1893) | Observation | code | 2345-7 (http://loinc.org) | Observation.code.coding[0]=2345-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1893) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1894) | Observation | code | 3094-0 (http://loinc.org) | Observation.code.coding[0]=3094-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1894) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1895) | Observation | code | 2160-0 (http://loinc.org) | Observation.code.coding[0]=2160-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1895) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1896) | Observation | code | 17861-6 (http://loinc.org) | Observation.code.coding[0]=17861-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1896) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1897) | Observation | code | 2951-2 (http://loinc.org) | Observation.code.coding[0]=2951-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1897) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1898) | Observation | code | 2823-3 (http://loinc.org) | Observation.code.coding[0]=2823-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1898) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1899) | Observation | code | 2075-0 (http://loinc.org) | Observation.code.coding[0]=2075-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1899) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1900) | Observation | code | 2028-9 (http://loinc.org) | Observation.code.coding[0]=2028-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1900) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1901) | Observation | code | 33914-3 (http://loinc.org) | Observation.code.coding[0]=33914-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1901) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1906) | Observation | code | 5792-7 (http://loinc.org) | Observation.code.coding[0]=5792-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1906) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1908) | Observation | code | 20505-4 (http://loinc.org) | Observation.code.coding[0]=20505-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1908) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1910) | Observation | code | 5797-6 (http://loinc.org) | Observation.code.coding[0]=5797-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1910) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1912) | Observation | code | 5811-5 (http://loinc.org) | Observation.code.coding[0]=5811-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1912) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1913) | Observation | code | 5803-2 (http://loinc.org) | Observation.code.coding[0]=5803-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1913) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1914) | Observation | code | 5804-0 (http://loinc.org) | Observation.code.coding[0]=5804-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1914) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1919) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1919) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1920) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1920) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1921) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1921) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1922) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1922) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1923) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1923) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1925) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1925) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1926) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1926) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1927) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1927) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1928) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1928) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1929) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1929) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1930) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1930) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1931) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1931) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1932) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1932) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1933) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1933) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1934) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1934) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1937) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1937) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1938) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1938) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1939) | Observation | code | 44261-6 (http://loinc.org) | Observation.code.coding[0]=44261-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1939) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1940) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1940) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1969) | Observation | code | 2345-7 (http://loinc.org) | Observation.code.coding[0]=2345-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1969) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1970) | Observation | code | 3094-0 (http://loinc.org) | Observation.code.coding[0]=3094-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1970) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1971) | Observation | code | 2160-0 (http://loinc.org) | Observation.code.coding[0]=2160-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1971) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1972) | Observation | code | 17861-6 (http://loinc.org) | Observation.code.coding[0]=17861-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1972) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1973) | Observation | code | 2951-2 (http://loinc.org) | Observation.code.coding[0]=2951-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1973) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1974) | Observation | code | 2823-3 (http://loinc.org) | Observation.code.coding[0]=2823-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1974) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1975) | Observation | code | 2075-0 (http://loinc.org) | Observation.code.coding[0]=2075-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1975) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1976) | Observation | code | 2028-9 (http://loinc.org) | Observation.code.coding[0]=2028-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1976) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1977) | Observation | code | 33914-3 (http://loinc.org) | Observation.code.coding[0]=33914-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1977) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1982) | Observation | code | 5792-7 (http://loinc.org) | Observation.code.coding[0]=5792-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1982) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1984) | Observation | code | 20505-4 (http://loinc.org) | Observation.code.coding[0]=20505-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1984) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1986) | Observation | code | 5797-6 (http://loinc.org) | Observation.code.coding[0]=5797-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1986) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1988) | Observation | code | 5811-5 (http://loinc.org) | Observation.code.coding[0]=5811-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1988) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1989) | Observation | code | 5803-2 (http://loinc.org) | Observation.code.coding[0]=5803-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1989) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1990) | Observation | code | 5804-0 (http://loinc.org) | Observation.code.coding[0]=5804-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1990) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1995) | Observation | code | 4548-4 (http://loinc.org) | Observation.code.coding[0]=4548-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1995) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1996) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1996) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1997) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1997) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1998) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1998) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1999) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1999) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2001) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2001) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2002) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2002) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2003) | Observation | code | 2339-0 (http://loinc.org) | Observation.code.coding[0]=2339-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2003) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2004) | Observation | code | 6299-2 (http://loinc.org) | Observation.code.coding[0]=6299-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2004) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2005) | Observation | code | 38483-4 (http://loinc.org) | Observation.code.coding[0]=38483-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2005) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2006) | Observation | code | 49765-1 (http://loinc.org) | Observation.code.coding[0]=49765-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2006) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2007) | Observation | code | 2947-0 (http://loinc.org) | Observation.code.coding[0]=2947-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2007) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2008) | Observation | code | 6298-4 (http://loinc.org) | Observation.code.coding[0]=6298-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2008) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2009) | Observation | code | 2069-3 (http://loinc.org) | Observation.code.coding[0]=2069-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2009) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2010) | Observation | code | 20565-8 (http://loinc.org) | Observation.code.coding[0]=20565-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2010) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2011) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2011) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2012) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2012) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2013) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2013) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2014) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2014) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2017) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2017) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2018) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2018) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2019) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2019) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2080) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2080) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2081) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2081) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2082) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2082) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2083) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2083) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2084) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2084) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2086) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2086) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2087) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2087) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2089) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2089) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2102) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2102) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2103) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2103) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2104) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2104) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2105) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2105) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2106) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2106) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2108) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2108) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2109) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2109) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2110) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2110) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2111) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2111) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2112) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2112) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2113) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2113) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2114) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2114) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2115) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2115) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2116) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2116) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2117) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2117) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2118) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2118) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2119) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2119) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2120) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2120) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2122) | Observation | code | 89204-2 (http://loinc.org) | Observation.code.coding[0]=89204-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2122) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2143) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2143) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2144) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2144) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2145) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2145) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2146) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2146) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2147) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2147) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2149) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2149) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2150) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2150) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2152) | Observation | code | 89204-2 (http://loinc.org) | Observation.code.coding[0]=89204-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2152) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2172) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2172) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2173) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2173) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2174) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2174) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2175) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2175) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2176) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2176) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2178) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2178) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2179) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2179) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2182) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2182) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2183) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2183) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2198) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2198) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2199) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2199) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2200) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2200) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2201) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2201) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2202) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2202) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2204) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2204) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2205) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2205) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2208) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2208) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2209) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2209) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2210) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2210) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2211) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2211) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2237) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2237) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2238) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2238) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2239) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2239) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2240) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2240) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2241) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2241) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2242) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2242) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2244) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2244) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2245) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2245) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2250) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2250) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2251) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2251) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2252) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2252) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2253) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2253) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2254) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2254) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2255) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2255) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2257) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2257) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2258) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2258) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2263) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2263) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2264) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2264) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2265) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2265) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2266) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2266) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2267) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2267) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2268) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2268) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2269) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2269) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2270) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2270) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2272) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2272) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2273) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2273) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2278) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2278) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2279) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2279) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2280) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2280) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2281) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2281) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2282) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2282) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2283) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2283) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2284) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2284) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2285) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2285) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2287) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2287) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2288) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2288) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2295) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2295) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2296) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2296) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2297) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2297) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2298) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2298) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2299) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2299) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2300) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2300) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2301) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2301) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2302) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2302) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2304) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2304) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2305) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2305) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2315) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2315) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2316) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2316) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2317) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2317) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2318) | Observation | code | 77606-2 (http://loinc.org) | Observation.code.coding[0]=77606-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2318) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2319) | Observation | code | 8289-1 (http://loinc.org) | Observation.code.coding[0]=8289-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2319) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2320) | Observation | code | 9843-4 (http://loinc.org) | Observation.code.coding[0]=9843-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2320) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2321) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2321) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2322) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2322) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2324) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2324) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2325) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2325) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2336) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2336) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2337) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2337) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2338) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2338) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2339) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2339) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2340) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2340) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2342) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2342) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2343) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2343) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2354) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2354) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2355) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2355) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2356) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2356) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2357) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2357) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2358) | Observation | code | 59576-9 (http://loinc.org) | Observation.code.coding[0]=59576-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2358) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2360) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2360) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2361) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2361) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2362) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2362) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2363) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2363) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2364) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2364) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2365) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2365) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2366) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2366) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2367) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2367) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2368) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2368) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2369) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2369) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2370) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2370) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2371) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2371) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2372) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2372) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2385) | Observation | code | 6206-7 (http://loinc.org) | Observation.code.coding[0]=6206-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2385) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2386) | Observation | code | 6273-7 (http://loinc.org) | Observation.code.coding[0]=6273-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2386) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2387) | Observation | code | 6082-2 (http://loinc.org) | Observation.code.coding[0]=6082-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2387) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2388) | Observation | code | 6246-3 (http://loinc.org) | Observation.code.coding[0]=6246-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2388) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2389) | Observation | code | 6276-0 (http://loinc.org) | Observation.code.coding[0]=6276-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2389) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2390) | Observation | code | 6106-9 (http://loinc.org) | Observation.code.coding[0]=6106-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2390) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2391) | Observation | code | 6248-9 (http://loinc.org) | Observation.code.coding[0]=6248-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2391) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2392) | Observation | code | 7258-7 (http://loinc.org) | Observation.code.coding[0]=7258-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2392) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2393) | Observation | code | 6189-5 (http://loinc.org) | Observation.code.coding[0]=6189-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2393) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2394) | Observation | code | 6085-5 (http://loinc.org) | Observation.code.coding[0]=6085-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2394) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2395) | Observation | code | 6833-8 (http://loinc.org) | Observation.code.coding[0]=6833-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2395) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2396) | Observation | code | 6095-4 (http://loinc.org) | Observation.code.coding[0]=6095-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2396) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2397) | Observation | code | 6075-6 (http://loinc.org) | Observation.code.coding[0]=6075-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2397) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2398) | Observation | code | 6844-5 (http://loinc.org) | Observation.code.coding[0]=6844-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2398) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2399) | Observation | code | 6158-0 (http://loinc.org) | Observation.code.coding[0]=6158-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2399) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2446) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2446) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2447) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2447) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2448) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2448) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2449) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2449) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2451) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2451) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2452) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2452) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2455) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2455) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2456) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2456) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2457) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2457) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2538) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2538) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2539) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2539) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2540) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2540) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2541) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2541) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2543) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2543) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2544) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2544) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2547) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2547) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2548) | Observation | code | 59460-6 (http://loinc.org) | Observation.code.coding[0]=59460-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2548) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2566) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2566) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2567) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2567) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2568) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2568) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2569) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2569) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2571) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2571) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2572) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2572) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2573) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2573) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2574) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2574) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2575) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2575) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2576) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2576) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2577) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2577) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2578) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2578) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2579) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2579) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2580) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2580) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2581) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2581) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2582) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2582) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2583) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2583) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2584) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2584) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2585) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2585) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2586) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2586) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2587) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2587) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2590) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2590) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2591) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2591) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2611) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2611) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2612) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2612) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2613) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2613) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2614) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2614) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2616) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2616) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2617) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2617) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2620) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2620) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2621) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2621) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2622) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2622) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2643) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2643) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2644) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2644) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2645) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2645) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2646) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2646) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2648) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2648) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2649) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2649) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2652) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2652) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2653) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2653) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2654) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2654) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2703) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2703) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2704) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2704) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2705) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2705) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2706) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2706) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2708) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2708) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2709) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2709) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2710) | Observation | code | 6690-2 (http://loinc.org) | Observation.code.coding[0]=6690-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2710) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2711) | Observation | code | 789-8 (http://loinc.org) | Observation.code.coding[0]=789-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2711) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2712) | Observation | code | 718-7 (http://loinc.org) | Observation.code.coding[0]=718-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2712) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2713) | Observation | code | 4544-3 (http://loinc.org) | Observation.code.coding[0]=4544-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2713) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2714) | Observation | code | 787-2 (http://loinc.org) | Observation.code.coding[0]=787-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2714) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2715) | Observation | code | 785-6 (http://loinc.org) | Observation.code.coding[0]=785-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2715) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2716) | Observation | code | 786-4 (http://loinc.org) | Observation.code.coding[0]=786-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2716) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2717) | Observation | code | 788-0 (http://loinc.org) | Observation.code.coding[0]=788-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2717) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2718) | Observation | code | 777-3 (http://loinc.org) | Observation.code.coding[0]=777-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2718) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2719) | Observation | code | 32207-3 (http://loinc.org) | Observation.code.coding[0]=32207-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2719) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2720) | Observation | code | 32623-1 (http://loinc.org) | Observation.code.coding[0]=32623-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2720) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2723) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2723) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2724) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2724) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2725) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2725) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2749) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2749) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2750) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2750) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2751) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2751) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2752) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2752) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2754) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2754) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2755) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2755) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2756) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2756) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2757) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2757) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2758) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2758) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2759) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2759) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2762) | Observation | code | 76504-0 (http://loinc.org) | Observation.code.coding[0]=76504-0 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2762) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2763) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2763) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2785) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2785) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2786) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2786) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2787) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2787) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2788) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2788) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2790) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2790) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2791) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2791) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2802) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2802) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2803) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2803) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2804) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2804) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2805) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2805) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2807) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2807) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2808) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2808) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2811) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2811) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2812) | Observation | code | 75626-2 (http://loinc.org) | Observation.code.coding[0]=75626-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2812) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2828) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2828) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2829) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2829) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2830) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2830) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2831) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2831) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2833) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2833) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2834) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2834) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2837) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2837) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2838) | Observation | code | 82667-7 (http://loinc.org) | Observation.code.coding[0]=82667-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2838) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2860) | Observation | code | 8310-5 (http://loinc.org) | Observation.code.coding[0]=8310-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2860) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2864) | Observation | code | 8302-2 (http://loinc.org) | Observation.code.coding[0]=8302-2 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2864) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2865) | Observation | code | 72514-3 (http://loinc.org) | Observation.code.coding[0]=72514-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2865) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2866) | Observation | code | 29463-7 (http://loinc.org) | Observation.code.coding[0]=29463-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2866) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2867) | Observation | code | 39156-5 (http://loinc.org) | Observation.code.coding[0]=39156-5 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2867) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2869) | Observation | code | 8867-4 (http://loinc.org) | Observation.code.coding[0]=8867-4 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2869) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2870) | Observation | code | 9279-1 (http://loinc.org) | Observation.code.coding[0]=9279-1 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2870) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2871) | Observation | code | 2093-3 (http://loinc.org) | Observation.code.coding[0]=2093-3 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2871) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2872) | Observation | code | 2571-8 (http://loinc.org) | Observation.code.coding[0]=2571-8 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2872) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2873) | Observation | code | 18262-6 (http://loinc.org) | Observation.code.coding[0]=18262-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2873) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2874) | Observation | code | 2085-9 (http://loinc.org) | Observation.code.coding[0]=2085-9 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2874) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2877) | Observation | code | 70274-6 (http://loinc.org) | Observation.code.coding[0]=70274-6 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2877) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2878) | Observation | code | 55758-7 (http://loinc.org) | Observation.code.coding[0]=55758-7 | field_rename:code->Observation.code | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2878) | Observation | status | final | final | passthrough:already_valid_fhir_status | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | address | 287 Johnson Loaf Unit 75 | {'line': ['287 Johnson Loaf Unit 75'], 'city': 'Worcester', 'state': 'MA', 'postalCode': '01545'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | birthDate | 1974-02-04 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | gender | male | male | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | identifier[mrn] | 1984dc2c-3b9b-3612-1299-e543df7b3300 | 1984dc2c-3b9b-3612-1299-e543df7b3300 | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | identifier[ssn] | 999-65-9793 | 999-65-9793 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/1557) | Patient | name | Hudson301, ['Alvaro283', 'Nathan164'] | {'family': 'Hudson301', 'given': ['Alvaro283', 'Nathan164']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | address | 384 Graham Station Apt 70 | {'line': ['384 Graham Station Apt 70'], 'city': 'Newton', 'state': 'MA', 'postalCode': '02462'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | birthDate | 2006-11-25 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | gender | female | female | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | identifier[mrn] | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | 245b5ac1-e700-c7e5-8f7f-4407ad4b9113 | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | identifier[ssn] | 999-78-3740 | 999-78-3740 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2043) | Patient | name | Schuppe920, ['Alyssa971', 'Roxane435'] | {'family': 'Schuppe920', 'given': ['Alyssa971', 'Roxane435']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | address | 941 Goldner Ranch | {'line': ['941 Goldner Ranch'], 'city': 'Woburn', 'state': 'MA', 'postalCode': '01890'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | birthDate | 2020-04-21 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | gender | female | female | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | identifier[mrn] | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | b53d1d00-0d43-cb5c-ab06-0d4811fbfdda | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | identifier[ssn] | 999-23-4364 | 999-23-4364 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2232) | Patient | name | Chavarría957, ['Amalia471', 'Rosalia943'] | {'family': 'Chavarría957', 'given': ['Amalia471', 'Rosalia943']} | field_rename:name | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | address | 204 Tillman Estate Apt 98 | {'line': ['204 Tillman Estate Apt 98'], 'city': 'East Dennis', 'state': 'MA', 'postalCode': '02641'} | field_rename:address | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | birthDate | 1956-10-31 | (pending unit/date normalization) | deferred_to_unit_mapper | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | gender | female | female | passthrough_or_default | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | identifier[mrn] | 1c1bfe1d-299d-eab4-8f92-3862a169086e | 1c1bfe1d-299d-eab4-8f92-3862a169086e | field_rename:mrn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | identifier[ssn] | 999-65-5993 | 999-65-5993 | field_rename:ssn->Patient.identifier | 1.0 |
| fhir (http://localhost:8888/fhir#Patient/2406) | Patient | name | Homenick806, ['Amber507', 'Isa815'] | {'family': 'Homenick806', 'given': ['Amber507', 'Isa815']} | field_rename:name | 1.0 |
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
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#Condition[0]) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#MedicationRequest[0]) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#Condition[0]) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#MedicationRequest[0]) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#Condition[0]) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#MedicationRequest[0]) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#Condition[0]) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#MedicationRequest[0]) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#Condition[0]) | Condition | code.system | SNOMED CT | http://snomed.info/sct | lookup_table:known_code_system_alias | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#MedicationRequest[0]) | MedicationRequest | code.system | RxNorm | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1559) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1562) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1565) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1569) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1572) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1585) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1596) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1606) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1614) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1621) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1628) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1637) | Condition | code.system | http://hl7.org/fhir/sid/icd-10 | http://hl7.org/fhir/sid/icd-10 | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1640) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1649) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1688) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1689) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1690) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1754) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1797) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1808) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1843) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1847) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1848) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1890) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1891) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1892) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1966) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1967) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/1968) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2061) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2064) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2069) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2072) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2079) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2100) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2101) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2168) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2169) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2170) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2171) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2196) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2197) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2234) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2294) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2314) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2335) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2353) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2379) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2412) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2415) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2425) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2428) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2431) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2434) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2437) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2444) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2445) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2534) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2535) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2536) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2537) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2565) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2609) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2610) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2640) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2641) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2642) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2671) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2672) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2675) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2678) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2681) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2686) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2689) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2692) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2699) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2700) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2701) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2702) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2747) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2748) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2780) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2800) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2801) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2825) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2826) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2827) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2852) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2859) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Condition/2863) | Condition | code.system | http://snomed.info/sct | http://snomed.info/sct | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1646) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1679) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1741) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1790) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1837) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1844) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1879) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1954) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1955) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2032) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2033) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2057) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2058) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2075) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2076) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2094) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2095) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2129) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2130) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2140) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2159) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2160) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2189) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2190) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2220) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2221) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2380) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2401) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2422) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2440) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2441) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2465) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2466) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2554) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2555) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2597) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2598) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2630) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2631) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2661) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2662) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2693) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2734) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2769) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2796) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2819) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2846) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2853) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2885) | MedicationRequest | code.system | http://www.nlm.nih.gov/research/umls/rxnorm | http://www.nlm.nih.gov/research/umls/rxnorm | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1650) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1651) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1652) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1653) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1654) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1656) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1657) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1658) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1659) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1660) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1661) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1662) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1663) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1664) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1665) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1668) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1691) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1692) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1693) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1694) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1695) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1697) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1698) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1699) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1700) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1701) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1702) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1703) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1704) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1705) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1706) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1707) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1708) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1709) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1710) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1711) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1712) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1713) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1714) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1715) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1716) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1717) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1718) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1719) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1720) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1721) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1724) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1725) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1726) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1755) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1756) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1757) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1758) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1759) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1761) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1762) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1763) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1764) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1765) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1766) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1767) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1768) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1769) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1770) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1773) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1774) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1798) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1809) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1810) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1811) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1812) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1813) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1815) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1816) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1817) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1818) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1819) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1820) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1821) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1822) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1823) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1824) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1827) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1849) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1850) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1851) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1852) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1853) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1855) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1856) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1857) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1858) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1859) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1860) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1861) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1862) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1863) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1864) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1867) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1893) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1894) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1895) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1896) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1897) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1898) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1899) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1900) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1901) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1906) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1908) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1910) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1912) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1913) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1914) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1919) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1920) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1921) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1922) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1923) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1925) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1926) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1927) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1928) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1929) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1930) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1931) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1932) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1933) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1934) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1937) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1938) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1939) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1940) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1969) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1970) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1971) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1972) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1973) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1974) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1975) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1976) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1977) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1982) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1984) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1986) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1988) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1989) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1990) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1995) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1996) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1997) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1998) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1999) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2001) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2002) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2003) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2004) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2005) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2006) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2007) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2008) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2009) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2010) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2011) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2012) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2013) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2014) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2017) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2018) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2019) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2080) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2081) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2082) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2083) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2084) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2086) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2087) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2089) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2102) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2103) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2104) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2105) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2106) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2108) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2109) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2110) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2111) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2112) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2113) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2114) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2115) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2116) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2117) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2118) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2119) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2120) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2122) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2143) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2144) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2145) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2146) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2147) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2149) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2150) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2152) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2172) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2173) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2174) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2175) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2176) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2178) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2179) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2182) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2183) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2198) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2199) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2200) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2201) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2202) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2204) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2205) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2208) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2209) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2210) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2211) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2237) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2238) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2239) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2240) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2241) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2242) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2244) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2245) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2250) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2251) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2252) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2253) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2254) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2255) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2257) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2258) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2263) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2264) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2265) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2266) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2267) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2268) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2269) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2270) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2272) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2273) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2278) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2279) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2280) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2281) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2282) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2283) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2284) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2285) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2287) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2288) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2295) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2296) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2297) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2298) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2299) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2300) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2301) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2302) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2304) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2305) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2315) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2316) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2317) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2318) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2319) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2320) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2321) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2322) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2324) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2325) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2336) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2337) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2338) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2339) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2340) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2342) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2343) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2354) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2355) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2356) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2357) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2358) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2360) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2361) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2362) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2363) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2364) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2365) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2366) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2367) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2368) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2369) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2370) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2371) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2372) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2385) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2386) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2387) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2388) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2389) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2390) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2391) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2392) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2393) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2394) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2395) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2396) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2397) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2398) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2399) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2446) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2447) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2448) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2449) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2451) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2452) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2455) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2456) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2457) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2538) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2539) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2540) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2541) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2543) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2544) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2547) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2548) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2566) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2567) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2568) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2569) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2571) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2572) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2573) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2574) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2575) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2576) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2577) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2578) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2579) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2580) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2581) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2582) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2583) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2584) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2585) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2586) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2587) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2590) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2591) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2611) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2612) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2613) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2614) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2616) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2617) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2620) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2621) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2622) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2643) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2644) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2645) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2646) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2648) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2649) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2652) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2653) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2654) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2703) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2704) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2705) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2706) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2708) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2709) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2710) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2711) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2712) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2713) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2714) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2715) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2716) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2717) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2718) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2719) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2720) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2723) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2724) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2725) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2749) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2750) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2751) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2752) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2754) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2755) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2756) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2757) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2758) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2759) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2762) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2763) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2785) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2786) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2787) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2788) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2790) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2791) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2802) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2803) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2804) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2805) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2807) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2808) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2811) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2812) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2828) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2829) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2830) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2831) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2833) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2834) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2837) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2838) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2860) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2864) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2865) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2866) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2867) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2869) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2870) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2871) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2872) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2873) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2874) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2877) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2878) | Observation | code.system | http://loinc.org | http://loinc.org | already_canonical | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Observation | code.system | LN | http://loinc.org | lookup_table:known_code_system_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | MedicationRequest | code.system | RXNORM | http://www.nlm.nih.gov/research/umls/rxnorm | lookup_table:known_code_system_alias | 1.0 |

## Unit & Value Harmonization

| Source | Resource | Field | Original | Harmonized | Rule | Confidence |
|---|---|---|---|---|---|---|
| fhir (http://localhost:8888/fhir#Observation/1650) | Observation | valueQuantity.unit | 5.81 % | 5.81 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1651) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1652) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1653) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1654) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1656) | Observation | valueQuantity.unit | 77.0 /min | 77.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1657) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1658) | Observation | valueQuantity.unit | 71.43 mg/dL | 71.43 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1659) | Observation | valueQuantity.unit | 17.15 mg/dL | 17.15 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1660) | Observation | valueQuantity.unit | 1.26 mg/dL | 1.26 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1661) | Observation | valueQuantity.unit | 8.6 mg/dL | 8.6 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1662) | Observation | valueQuantity.unit | 139.77 mmol/L | 139.77 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1663) | Observation | valueQuantity.unit | 4.02 mmol/L | 4.02 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1664) | Observation | valueQuantity.unit | 106.82 mmol/L | 106.82 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1665) | Observation | valueQuantity.unit | 23.97 mmol/L | 23.97 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1668) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1691) | Observation | valueQuantity.unit | 6.19 % | 6.19 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1692) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1693) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1694) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1695) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1697) | Observation | valueQuantity.unit | 68.0 /min | 68.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1698) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1699) | Observation | valueQuantity.unit | 88.57 mg/dL | 88.57 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1700) | Observation | valueQuantity.unit | 12.74 mg/dL | 12.74 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1701) | Observation | valueQuantity.unit | 1.37 mg/dL | 1.37 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1702) | Observation | valueQuantity.unit | 10.01 mg/dL | 10.01 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1703) | Observation | valueQuantity.unit | 139.71 mmol/L | 139.71 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1704) | Observation | valueQuantity.unit | 4.11 mmol/L | 4.11 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1705) | Observation | valueQuantity.unit | 106.79 mmol/L | 106.79 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1706) | Observation | valueQuantity.unit | 27.04 mmol/L | 27.04 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1707) | Observation | valueQuantity.unit | 161.47 mg/dL | 161.47 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1708) | Observation | valueQuantity.unit | 142.9 mg/dL | 142.9 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1709) | Observation | valueQuantity.unit | 70.2 mg/dL | 70.2 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1710) | Observation | valueQuantity.unit | 62.69 mg/dL | 62.69 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1711) | Observation | valueQuantity.unit | 8.1538 10*3/uL | 8.1538 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1712) | Observation | valueQuantity.unit | 4.5581 10*6/uL | 4.5581 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1713) | Observation | valueQuantity.unit | 15.272 g/dL | 15.272 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1714) | Observation | valueQuantity.unit | 41.245 % | 41.245 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1715) | Observation | valueQuantity.unit | 85.539 fL | 85.539 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1716) | Observation | valueQuantity.unit | 30.48 pg | 30.48 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1717) | Observation | valueQuantity.unit | 34.655 g/dL | 34.655 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1718) | Observation | valueQuantity.unit | 44.607 fL | 44.607 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1719) | Observation | valueQuantity.unit | 264.81 10*3/uL | 264.81 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1720) | Observation | valueQuantity.unit | 301.99 fL | 301.99 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1721) | Observation | valueQuantity.unit | 10.924 fL | 10.924 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1724) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1725) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1726) | Observation | valueQuantity.unit | 5.0 {score} | 5.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1755) | Observation | valueQuantity.unit | 6.25 % | 6.25 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1756) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1757) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1758) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1759) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1761) | Observation | valueQuantity.unit | 66.0 /min | 66.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1762) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1763) | Observation | valueQuantity.unit | 79.49 mg/dL | 79.49 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1764) | Observation | valueQuantity.unit | 18.44 mg/dL | 18.44 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1765) | Observation | valueQuantity.unit | 1.24 mg/dL | 1.24 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1766) | Observation | valueQuantity.unit | 9.73 mg/dL | 9.73 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1767) | Observation | valueQuantity.unit | 139.97 mmol/L | 139.97 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1768) | Observation | valueQuantity.unit | 4.77 mmol/L | 4.77 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1769) | Observation | valueQuantity.unit | 104.04 mmol/L | 104.04 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1770) | Observation | valueQuantity.unit | 21.93 mmol/L | 21.93 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1773) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1774) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1798) | Observation | valueQuantity.unit | 37.764 Cel | 37.764 Cel | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1809) | Observation | valueQuantity.unit | 6.39 % | 6.39 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1810) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1811) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1812) | Observation | valueQuantity.unit | 98.5 kg | 98.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1813) | Observation | valueQuantity.unit | 31.23 kg/m2 | 31.23 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1815) | Observation | valueQuantity.unit | 72.0 /min | 72.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1816) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1817) | Observation | valueQuantity.unit | 88.49 mg/dL | 88.49 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1818) | Observation | valueQuantity.unit | 17.04 mg/dL | 17.04 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1819) | Observation | valueQuantity.unit | 1.23 mg/dL | 1.23 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1820) | Observation | valueQuantity.unit | 9.52 mg/dL | 9.52 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1821) | Observation | valueQuantity.unit | 139.81 mmol/L | 139.81 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1822) | Observation | valueQuantity.unit | 4.95 mmol/L | 4.95 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1823) | Observation | valueQuantity.unit | 102.84 mmol/L | 102.84 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1824) | Observation | valueQuantity.unit | 26.2 mmol/L | 26.2 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1827) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1849) | Observation | valueQuantity.unit | 5.89 % | 5.89 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1850) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1851) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1852) | Observation | valueQuantity.unit | 97.9 kg | 97.9 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1853) | Observation | valueQuantity.unit | 31.03 kg/m2 | 31.03 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1855) | Observation | valueQuantity.unit | 86.0 /min | 86.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1856) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1857) | Observation | valueQuantity.unit | 92.12 mg/dL | 92.12 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1858) | Observation | valueQuantity.unit | 13.61 mg/dL | 13.61 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1859) | Observation | valueQuantity.unit | 1.21 mg/dL | 1.21 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1860) | Observation | valueQuantity.unit | 9.3 mg/dL | 9.3 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1861) | Observation | valueQuantity.unit | 137.76 mmol/L | 137.76 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1862) | Observation | valueQuantity.unit | 3.8 mmol/L | 3.8 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1863) | Observation | valueQuantity.unit | 109.27 mmol/L | 109.27 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1864) | Observation | valueQuantity.unit | 21.41 mmol/L | 21.41 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1867) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1893) | Observation | valueQuantity.unit | 69.6 mg/dL | 69.6 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1894) | Observation | valueQuantity.unit | 15.86 mg/dL | 15.86 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1895) | Observation | valueQuantity.unit | 1.5245 mg/dL | 1.5245 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1896) | Observation | valueQuantity.unit | 9.16 mg/dL | 9.16 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1897) | Observation | valueQuantity.unit | 140.94 mmol/L | 140.94 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1898) | Observation | valueQuantity.unit | 4.69 mmol/L | 4.69 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1899) | Observation | valueQuantity.unit | 105.27 mmol/L | 105.27 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1900) | Observation | valueQuantity.unit | 22.57 mmol/L | 22.57 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1901) | Observation | valueQuantity.unit | 127.32 mL/min/{1.73_m2} | 127.32 mL/min/{1.73_m2} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1906) | Observation | valueQuantity.unit | 0.91253 mg/dL | 0.91253 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1908) | Observation | valueQuantity.unit | 0.54708 mg/dL | 0.54708 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1910) | Observation | valueQuantity.unit | 13.233 mg/dL | 13.233 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1912) | Observation | valueQuantity.unit | 1.0085 {nominal} | 1.0085 {nominal} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1913) | Observation | valueQuantity.unit | 6.6984 pH | 6.6984 pH | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1914) | Observation | valueQuantity.unit | 75.118 mg/dL | 75.118 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1919) | Observation | valueQuantity.unit | 5.9 % | 5.9 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1920) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1921) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1922) | Observation | valueQuantity.unit | 93.2 kg | 93.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1923) | Observation | valueQuantity.unit | 29.54 kg/m2 | 29.54 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1925) | Observation | valueQuantity.unit | 94.0 /min | 94.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1926) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1927) | Observation | valueQuantity.unit | 69.6 mg/dL | 69.6 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1928) | Observation | valueQuantity.unit | 15.86 mg/dL | 15.86 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1929) | Observation | valueQuantity.unit | 1.67 mg/dL | 1.67 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1930) | Observation | valueQuantity.unit | 9.16 mg/dL | 9.16 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1931) | Observation | valueQuantity.unit | 140.94 mmol/L | 140.94 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1932) | Observation | valueQuantity.unit | 4.69 mmol/L | 4.69 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1933) | Observation | valueQuantity.unit | 105.27 mmol/L | 105.27 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1934) | Observation | valueQuantity.unit | 22.57 mmol/L | 22.57 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1937) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1938) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1939) | Observation | valueQuantity.unit | 13.0 {score} | 13.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1940) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1969) | Observation | valueQuantity.unit | 87.13 mg/dL | 87.13 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1970) | Observation | valueQuantity.unit | 14.97 mg/dL | 14.97 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1971) | Observation | valueQuantity.unit | 1.7942 mg/dL | 1.7942 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1972) | Observation | valueQuantity.unit | 8.99 mg/dL | 8.99 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1973) | Observation | valueQuantity.unit | 142.37 mmol/L | 142.37 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1974) | Observation | valueQuantity.unit | 4.73 mmol/L | 4.73 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1975) | Observation | valueQuantity.unit | 105.35 mmol/L | 105.35 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1976) | Observation | valueQuantity.unit | 28.59 mmol/L | 28.59 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1977) | Observation | valueQuantity.unit | 149.41 mL/min/{1.73_m2} | 149.41 mL/min/{1.73_m2} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1982) | Observation | valueQuantity.unit | 2.1639 mg/dL | 2.1639 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1984) | Observation | valueQuantity.unit | 0.53442 mg/dL | 0.53442 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1986) | Observation | valueQuantity.unit | 14.592 mg/dL | 14.592 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1988) | Observation | valueQuantity.unit | 1.0132 {nominal} | 1.0132 {nominal} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1989) | Observation | valueQuantity.unit | 5.3013 pH | 5.3013 pH | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1990) | Observation | valueQuantity.unit | 113.54 mg/dL | 113.54 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1995) | Observation | valueQuantity.unit | 3.05 % | 3.05 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1996) | Observation | valueQuantity.unit | 177.6 cm | 177.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1997) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1998) | Observation | valueQuantity.unit | 90.5 kg | 90.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/1999) | Observation | valueQuantity.unit | 28.71 kg/m2 | 28.71 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2001) | Observation | valueQuantity.unit | 63.0 /min | 63.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2002) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2003) | Observation | valueQuantity.unit | 87.13 mg/dL | 87.13 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2004) | Observation | valueQuantity.unit | 14.97 mg/dL | 14.97 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2005) | Observation | valueQuantity.unit | 1.41 mg/dL | 1.41 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2006) | Observation | valueQuantity.unit | 8.99 mg/dL | 8.99 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2007) | Observation | valueQuantity.unit | 142.37 mmol/L | 142.37 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2008) | Observation | valueQuantity.unit | 4.73 mmol/L | 4.73 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2009) | Observation | valueQuantity.unit | 105.35 mmol/L | 105.35 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2010) | Observation | valueQuantity.unit | 28.59 mmol/L | 28.59 mmol/L | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2011) | Observation | valueQuantity.unit | 148.56 mg/dL | 148.56 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2012) | Observation | valueQuantity.unit | 133.5 mg/dL | 133.5 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2013) | Observation | valueQuantity.unit | 70.34 mg/dL | 70.34 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2014) | Observation | valueQuantity.unit | 51.52 mg/dL | 51.52 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2017) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2018) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2019) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2080) | Observation | valueQuantity.unit | 166.0 cm | 166.0 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2081) | Observation | valueQuantity.unit | 4.0 {score} | 4.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2082) | Observation | valueQuantity.unit | 60.0 kg | 60.0 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2083) | Observation | valueQuantity.unit | 21.8 kg/m2 | 21.8 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2084) | Observation | valueQuantity.unit | 70.286 % | 70.286 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2086) | Observation | valueQuantity.unit | 69.0 /min | 69.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2087) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2089) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2102) | Observation | valueQuantity.unit | 166.6 cm | 166.6 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2103) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2104) | Observation | valueQuantity.unit | 64.5 kg | 64.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2105) | Observation | valueQuantity.unit | 23.24 kg/m2 | 23.24 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2106) | Observation | valueQuantity.unit | 77.038 % | 77.038 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2108) | Observation | valueQuantity.unit | 93.0 /min | 93.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2109) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2110) | Observation | valueQuantity.unit | 8.9275 10*3/uL | 8.9275 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2111) | Observation | valueQuantity.unit | 5.3132 10*6/uL | 5.3132 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2112) | Observation | valueQuantity.unit | 12.362 g/dL | 12.362 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2113) | Observation | valueQuantity.unit | 49.276 % | 49.276 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2114) | Observation | valueQuantity.unit | 82.058 fL | 82.058 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2115) | Observation | valueQuantity.unit | 30.522 pg | 30.522 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2116) | Observation | valueQuantity.unit | 33.508 g/dL | 33.508 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2117) | Observation | valueQuantity.unit | 42.194 fL | 42.194 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2118) | Observation | valueQuantity.unit | 185.69 10*3/uL | 185.69 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2119) | Observation | valueQuantity.unit | 517.84 fL | 517.84 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2120) | Observation | valueQuantity.unit | 9.7151 fL | 9.7151 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2122) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2143) | Observation | valueQuantity.unit | 166.9 cm | 166.9 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2144) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2145) | Observation | valueQuantity.unit | 63.1 kg | 63.1 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2146) | Observation | valueQuantity.unit | 22.64 kg/m2 | 22.64 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2147) | Observation | valueQuantity.unit | 68.631 % | 68.631 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2149) | Observation | valueQuantity.unit | 81.0 /min | 81.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2150) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2152) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2172) | Observation | valueQuantity.unit | 167.1 cm | 167.1 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2173) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2174) | Observation | valueQuantity.unit | 62.8 kg | 62.8 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2175) | Observation | valueQuantity.unit | 22.5 kg/m2 | 22.5 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2176) | Observation | valueQuantity.unit | 63.677 % | 63.677 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2178) | Observation | valueQuantity.unit | 88.0 /min | 88.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2179) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2182) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2183) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2198) | Observation | valueQuantity.unit | 167.2 cm | 167.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2199) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2200) | Observation | valueQuantity.unit | 71.7 kg | 71.7 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2201) | Observation | valueQuantity.unit | 25.65 kg/m2 | 25.65 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2202) | Observation | valueQuantity.unit | 83.002 % | 83.002 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2204) | Observation | valueQuantity.unit | 75.0 /min | 75.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2205) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2208) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2209) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2210) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2211) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2237) | Observation | valueQuantity.unit | 84.2 cm | 84.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2238) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2239) | Observation | valueQuantity.unit | 13.2 kg | 13.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2240) | Observation | valueQuantity.unit | 94.366 % | 94.366 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2241) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2242) | Observation | valueQuantity.unit | 48.55 cm | 48.55 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2244) | Observation | valueQuantity.unit | 90.0 /min | 90.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2245) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2250) | Observation | valueQuantity.unit | 90.2 cm | 90.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2251) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2252) | Observation | valueQuantity.unit | 14.6 kg | 14.6 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2253) | Observation | valueQuantity.unit | 92.65 % | 92.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2254) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2255) | Observation | valueQuantity.unit | 49.61 cm | 49.61 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2257) | Observation | valueQuantity.unit | 72.0 /min | 72.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2258) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2263) | Observation | valueQuantity.unit | 94.9 cm | 94.9 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2264) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2265) | Observation | valueQuantity.unit | 15.8 kg | 15.8 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2266) | Observation | valueQuantity.unit | 89.961 % | 89.961 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2267) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2268) | Observation | valueQuantity.unit | 50.4 cm | 50.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2269) | Observation | valueQuantity.unit | 17.61 kg/m2 | 17.61 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2270) | Observation | valueQuantity.unit | 85.392 % | 85.392 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2272) | Observation | valueQuantity.unit | 79.0 /min | 79.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2273) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2278) | Observation | valueQuantity.unit | 99.2 cm | 99.2 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2279) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2280) | Observation | valueQuantity.unit | 16.6 kg | 16.6 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2281) | Observation | valueQuantity.unit | 84.557 % | 84.557 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2282) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2283) | Observation | valueQuantity.unit | 51.01 cm | 51.01 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2284) | Observation | valueQuantity.unit | 16.83 kg/m2 | 16.83 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2285) | Observation | valueQuantity.unit | 78.619 % | 78.619 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2287) | Observation | valueQuantity.unit | 80.0 /min | 80.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2288) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2295) | Observation | valueQuantity.unit | 103.0 cm | 103.0 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2296) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2297) | Observation | valueQuantity.unit | 17.2 kg | 17.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2298) | Observation | valueQuantity.unit | 79.852 % | 79.852 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2299) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2300) | Observation | valueQuantity.unit | 51.06 cm | 51.06 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2301) | Observation | valueQuantity.unit | 16.25 kg/m2 | 16.25 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2302) | Observation | valueQuantity.unit | 71.539 % | 71.539 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2304) | Observation | valueQuantity.unit | 77.0 /min | 77.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2305) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2315) | Observation | valueQuantity.unit | 106.7 cm | 106.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2316) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2317) | Observation | valueQuantity.unit | 18.2 kg | 18.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2318) | Observation | valueQuantity.unit | 79.852 % | 79.852 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2319) | Observation | valueQuantity.unit | 94.65 % | 94.65 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2320) | Observation | valueQuantity.unit | 51.06 cm | 51.06 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2321) | Observation | valueQuantity.unit | 16.02 kg/m2 | 16.02 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2322) | Observation | valueQuantity.unit | 70.16 % | 70.16 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2324) | Observation | valueQuantity.unit | 71.0 /min | 71.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2325) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2336) | Observation | valueQuantity.unit | 114.3 cm | 114.3 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2337) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2338) | Observation | valueQuantity.unit | 21.4 kg | 21.4 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2339) | Observation | valueQuantity.unit | 16.41 kg/m2 | 16.41 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2340) | Observation | valueQuantity.unit | 79.875 % | 79.875 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2342) | Observation | valueQuantity.unit | 99.0 /min | 99.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2343) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2354) | Observation | valueQuantity.unit | 121.9 cm | 121.9 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2355) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2356) | Observation | valueQuantity.unit | 25.0 kg | 25.0 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2357) | Observation | valueQuantity.unit | 16.78 kg/m2 | 16.78 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2358) | Observation | valueQuantity.unit | 81.852 % | 81.852 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2360) | Observation | valueQuantity.unit | 99.0 /min | 99.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2361) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2362) | Observation | valueQuantity.unit | 9.9078 10*3/uL | 9.9078 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2363) | Observation | valueQuantity.unit | 4.0932 10*6/uL | 4.0932 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2364) | Observation | valueQuantity.unit | 13.051 g/dL | 13.051 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2365) | Observation | valueQuantity.unit | 44.117 % | 44.117 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2366) | Observation | valueQuantity.unit | 84.843 fL | 84.843 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2367) | Observation | valueQuantity.unit | 29.084 pg | 29.084 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2368) | Observation | valueQuantity.unit | 35.839 g/dL | 35.839 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2369) | Observation | valueQuantity.unit | 45.932 fL | 45.932 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2370) | Observation | valueQuantity.unit | 183.61 10*3/uL | 183.61 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2371) | Observation | valueQuantity.unit | 316.64 fL | 316.64 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2372) | Observation | valueQuantity.unit | 12.147 fL | 12.147 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2385) | Observation | valueQuantity.unit | 0.027036 kU/L | 0.027036 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2386) | Observation | valueQuantity.unit | 0.29986 kU/L | 0.29986 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2387) | Observation | valueQuantity.unit | 0.11168 kU/L | 0.11168 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2388) | Observation | valueQuantity.unit | 0.21993 kU/L | 0.21993 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2389) | Observation | valueQuantity.unit | 0.054537 kU/L | 0.054537 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2390) | Observation | valueQuantity.unit | 0.15471 kU/L | 0.15471 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2391) | Observation | valueQuantity.unit | 0.29853 kU/L | 0.29853 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2392) | Observation | valueQuantity.unit | 0.045406 kU/L | 0.045406 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2393) | Observation | valueQuantity.unit | 0.3011 kU/L | 0.3011 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2394) | Observation | valueQuantity.unit | 0.1349 kU/L | 0.1349 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2395) | Observation | valueQuantity.unit | 0.33323 kU/L | 0.33323 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2396) | Observation | valueQuantity.unit | 0.1867 kU/L | 0.1867 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2397) | Observation | valueQuantity.unit | 0.25043 kU/L | 0.25043 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2398) | Observation | valueQuantity.unit | 0.10455 kU/L | 0.10455 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2399) | Observation | valueQuantity.unit | 0.26392 kU/L | 0.26392 kU/L | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2446) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2447) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2448) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2449) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2451) | Observation | valueQuantity.unit | 71.0 /min | 71.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2452) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2455) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2456) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2457) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2538) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2539) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2540) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2541) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2543) | Observation | valueQuantity.unit | 90.0 /min | 90.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2544) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2547) | Observation | valueQuantity.unit | 11.0 {score} | 11.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2548) | Observation | valueQuantity.unit | 90.0 {#} | 90.0 {#} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2566) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2567) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2568) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2569) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2571) | Observation | valueQuantity.unit | 94.0 /min | 94.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2572) | Observation | valueQuantity.unit | 14.0 /min | 14.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2573) | Observation | valueQuantity.unit | 185.07 mg/dL | 185.07 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2574) | Observation | valueQuantity.unit | 143.85 mg/dL | 143.85 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2575) | Observation | valueQuantity.unit | 122.15 mg/dL | 122.15 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2576) | Observation | valueQuantity.unit | 34.14 mg/dL | 34.14 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2577) | Observation | valueQuantity.unit | 7.2921 10*3/uL | 7.2921 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2578) | Observation | valueQuantity.unit | 4.8758 10*6/uL | 4.8758 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2579) | Observation | valueQuantity.unit | 12.96 g/dL | 12.96 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2580) | Observation | valueQuantity.unit | 35.147 % | 35.147 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2581) | Observation | valueQuantity.unit | 91.807 fL | 91.807 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2582) | Observation | valueQuantity.unit | 32.52 pg | 32.52 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2583) | Observation | valueQuantity.unit | 34.267 g/dL | 34.267 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2584) | Observation | valueQuantity.unit | 45.361 fL | 45.361 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2585) | Observation | valueQuantity.unit | 351.2 10*3/uL | 351.2 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2586) | Observation | valueQuantity.unit | 270.48 fL | 270.48 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2587) | Observation | valueQuantity.unit | 9.6119 fL | 9.6119 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2590) | Observation | valueQuantity.unit | 4.0 {score} | 4.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2591) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2611) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2612) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2613) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2614) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2616) | Observation | valueQuantity.unit | 82.0 /min | 82.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2617) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2620) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2621) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2622) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2643) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2644) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2645) | Observation | valueQuantity.unit | 67.2 kg | 67.2 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2646) | Observation | valueQuantity.unit | 27.72 kg/m2 | 27.72 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2648) | Observation | valueQuantity.unit | 98.0 /min | 98.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2649) | Observation | valueQuantity.unit | 12.0 /min | 12.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2652) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2653) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2654) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2703) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2704) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2705) | Observation | valueQuantity.unit | 97.5 kg | 97.5 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2706) | Observation | valueQuantity.unit | 29.64 kg/m2 | 29.64 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2708) | Observation | valueQuantity.unit | 73.0 /min | 73.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2709) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2710) | Observation | valueQuantity.unit | 5.7653 10*3/uL | 5.7653 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2711) | Observation | valueQuantity.unit | 5.1784 10*6/uL | 5.1784 10*6/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2712) | Observation | valueQuantity.unit | 14.807 g/dL | 14.807 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2713) | Observation | valueQuantity.unit | 48.655 % | 48.655 % | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2714) | Observation | valueQuantity.unit | 90.545 fL | 90.545 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2715) | Observation | valueQuantity.unit | 32.992 pg | 32.992 pg | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2716) | Observation | valueQuantity.unit | 34.37 g/dL | 34.37 g/dL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2717) | Observation | valueQuantity.unit | 42.698 fL | 42.698 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2718) | Observation | valueQuantity.unit | 351.37 10*3/uL | 351.37 10*3/uL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2719) | Observation | valueQuantity.unit | 289.45 fL | 289.45 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2720) | Observation | valueQuantity.unit | 11.651 fL | 11.651 fL | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2723) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2724) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2725) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2749) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2750) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2751) | Observation | valueQuantity.unit | 99.0 kg | 99.0 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2752) | Observation | valueQuantity.unit | 30.08 kg/m2 | 30.08 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2754) | Observation | valueQuantity.unit | 89.0 /min | 89.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2755) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2756) | Observation | valueQuantity.unit | 191.72 mg/dL | 191.72 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2757) | Observation | valueQuantity.unit | 109.19 mg/dL | 109.19 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2758) | Observation | valueQuantity.unit | 118.07 mg/dL | 118.07 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2759) | Observation | valueQuantity.unit | 51.81 mg/dL | 51.81 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2762) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2763) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2785) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2786) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2787) | Observation | valueQuantity.unit | 90.4 kg | 90.4 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2788) | Observation | valueQuantity.unit | 27.47 kg/m2 | 27.47 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2790) | Observation | valueQuantity.unit | 64.0 /min | 64.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2791) | Observation | valueQuantity.unit | 16.0 /min | 16.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2802) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2803) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2804) | Observation | valueQuantity.unit | 92.8 kg | 92.8 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2805) | Observation | valueQuantity.unit | 28.19 kg/m2 | 28.19 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2807) | Observation | valueQuantity.unit | 71.0 /min | 71.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2808) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2811) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2812) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2828) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2829) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2830) | Observation | valueQuantity.unit | 93.6 kg | 93.6 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2831) | Observation | valueQuantity.unit | 28.43 kg/m2 | 28.43 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2833) | Observation | valueQuantity.unit | 76.0 /min | 76.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2834) | Observation | valueQuantity.unit | 15.0 /min | 15.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2837) | Observation | valueQuantity.unit | 2.0 {score} | 2.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2838) | Observation | valueQuantity.unit | 1.0 {score} | 1.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2860) | Observation | valueQuantity.unit | 37.593 Cel | 37.593 Cel | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2864) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2865) | Observation | valueQuantity.unit | 3.0 {score} | 3.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2866) | Observation | valueQuantity.unit | 95.1 kg | 95.1 kg | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2867) | Observation | valueQuantity.unit | 28.9 kg/m2 | 28.9 kg/m2 | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2869) | Observation | valueQuantity.unit | 89.0 /min | 89.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2870) | Observation | valueQuantity.unit | 13.0 /min | 13.0 /min | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2871) | Observation | valueQuantity.unit | 147.74 mg/dL | 147.74 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2872) | Observation | valueQuantity.unit | 146.46 mg/dL | 146.46 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2873) | Observation | valueQuantity.unit | 54.19 mg/dL | 54.19 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2874) | Observation | valueQuantity.unit | 64.25 mg/dL | 64.25 mg/dL | lookup_table:ucum_alias | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2877) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| fhir (http://localhost:8888/fhir#Observation/2878) | Observation | valueQuantity.unit | 0.0 {score} | 0.0 {score} | already_ucum | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alvaro283_hudson301_oru_r01.hl7) | Observation | valueQuantity.unit | 5.81 % | 5.81 % | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/alyssa971_schuppe920_oru_r01.hl7) | Observation | valueQuantity.unit | 166.0 cm | 166.0 cm | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amalia471_chavarría957_oru_r01.hl7) | Observation | valueQuantity.unit | 84.2 cm | 84.2 cm | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/amber507_homenick806_oru_r01.hl7) | Observation | valueQuantity.unit | 155.7 cm | 155.7 cm | lookup_table:ucum_alias | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_oru_r01.hl7) | Observation | valueQuantity.unit | 181.4 cm | 181.4 cm | lookup_table:ucum_alias | 1.0 |

## Conflict & Duplicate Resolution

| Source | Resource | Field | Original | Harmonized | Rule | Confidence |
|---|---|---|---|---|---|---|
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alvaro283_hudson301.xml#MedicationRequest[0]) | MedicationRequest | status | completed (authored 2021-06-21) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/alyssa971_schuppe920.xml#MedicationRequest[0]) | MedicationRequest | status | active | active | consistent_across_sources | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amalia471_chavarría957.xml#MedicationRequest[0]) | MedicationRequest | status | active | active | consistent_across_sources | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/amber507_homenick806.xml#MedicationRequest[0]) | MedicationRequest | status | active | active | consistent_across_sources | 1.0 |
| ccda (/home/storage/jonaid/projects/patent_record/data/ccda_docs/arnold338_hartmann983.xml#MedicationRequest[0]) | MedicationRequest | status | completed (authored 2021-06-01) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1646) | MedicationRequest | status | completed (authored 2021-06-21T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1679) | MedicationRequest | status | completed (authored 2022-06-27T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1741) | MedicationRequest | status | completed (authored 2023-07-03T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1790) | MedicationRequest | status | completed (authored 2023-10-23T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1837) | MedicationRequest | status | completed (authored 2024-07-08T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1844) | MedicationRequest | status | completed | completed | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1879) | MedicationRequest | status | completed (authored 2025-07-14T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1954) | MedicationRequest | status | completed (authored 2026-02-09T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2033 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/1955) | MedicationRequest | status | completed (authored 2026-02-09T21:20:53+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2032 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2032) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2033) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2058) | MedicationRequest | status | active | active | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2075) | MedicationRequest | status | completed (authored 2020-12-26T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2220 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2076) | MedicationRequest | status | completed (authored 2020-12-26T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2221 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2094) | MedicationRequest | status | completed (authored 2022-01-01T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2220 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2095) | MedicationRequest | status | completed (authored 2022-01-01T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2221 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2129) | MedicationRequest | status | completed (authored 2023-01-07T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2220 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2130) | MedicationRequest | status | completed (authored 2023-01-07T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2221 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2140) | MedicationRequest | status | completed | completed | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2159) | MedicationRequest | status | completed (authored 2024-01-13T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2220 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2160) | MedicationRequest | status | completed (authored 2024-01-13T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2221 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2189) | MedicationRequest | status | completed (authored 2025-01-18T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2220 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2190) | MedicationRequest | status | completed (authored 2025-01-18T05:39:44+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2221 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2220) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2221) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2401) | MedicationRequest | status | active | active | single_source_no_conflict | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2440) | MedicationRequest | status | completed (authored 2021-07-07T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2661 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2441) | MedicationRequest | status | completed (authored 2021-07-07T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2662 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2465) | MedicationRequest | status | completed (authored 2021-09-15T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2661 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2466) | MedicationRequest | status | completed (authored 2021-09-15T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2662 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2554) | MedicationRequest | status | completed (authored 2022-09-21T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2661 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2555) | MedicationRequest | status | completed (authored 2022-09-21T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2662 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2597) | MedicationRequest | status | completed (authored 2023-09-27T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2661 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2598) | MedicationRequest | status | completed (authored 2023-09-27T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2662 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2630) | MedicationRequest | status | completed (authored 2024-10-02T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2661 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2631) | MedicationRequest | status | completed (authored 2024-10-02T11:46:16+06:00) | superseded_by:fhir:http://localhost:8888/fhir#MedicationRequest/2662 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2661) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2662) | MedicationRequest | status | active,completed | active | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2693) | MedicationRequest | status | completed (authored 2021-06-01T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2734) | MedicationRequest | status | completed (authored 2022-06-07T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2769) | MedicationRequest | status | completed (authored 2023-06-13T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2796) | MedicationRequest | status | completed (authored 2024-06-18T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2819) | MedicationRequest | status | completed (authored 2025-06-24T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2846) | MedicationRequest | status | completed (authored 2025-10-28T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2853) | MedicationRequest | status | completed (authored 2025-11-04T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| fhir (http://localhost:8888/fhir#MedicationRequest/2885) | MedicationRequest | status | active (authored 2026-06-30T05:21:51+06:00) | superseded_by:hl7v2:/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7 | most_recent_source_wins | 1.0 |
| hl7v2 (/home/storage/jonaid/projects/patent_record/data/hl7v2_feeds/arnold338_hartmann983_rds_o13.hl7) | MedicationRequest | status | active,completed | completed | most_recent_source_wins | 1.0 |
