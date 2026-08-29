"""Phase 3e: harmonization_log.py -- the structured decision log and its
generated markdown rollup."""

from harmonization.harmonization_log import HarmonizationLog, HarmonizationLogEntry, render_markdown


def _entry(source_type="hl7v2", source_file_ref="b.hl7", resource_type="Condition", field="code", confidence=1.0):
    return HarmonizationLogEntry(
        stage="terminology",
        source_type=source_type,
        source_file_ref=source_file_ref,
        resource_type=resource_type,
        field=field,
        original_value="LN",
        harmonized_value="http://loinc.org",
        rule_applied="lookup_table:known_code_system_alias",
        confidence=confidence,
    )


def test_entries_are_sorted_deterministically_not_by_insertion_order():
    log = HarmonizationLog()
    log.add(_entry(source_type="hl7v2", source_file_ref="b.hl7"))
    log.add(_entry(source_type="ccda", source_file_ref="a.xml"))
    log.add(_entry(source_type="fhir", source_file_ref="c"))

    ordered_source_types = [e.source_type for e in log.entries]
    assert ordered_source_types == sorted(ordered_source_types)


def test_by_stage_filters_correctly():
    log = HarmonizationLog()
    log.add(HarmonizationLogEntry("structural", "hl7v2", "x", "Patient", "gender", "M", "male", "lookup_table", 1.0))
    log.add(HarmonizationLogEntry("terminology", "hl7v2", "x", "Condition", "code", "a", "b", "lookup_table", 1.0))

    assert len(log.by_stage("structural")) == 1
    assert len(log.by_stage("terminology")) == 1
    assert len(log.by_stage("unit")) == 0


def test_unmapped_or_flagged_returns_only_zero_confidence_entries():
    log = HarmonizationLog()
    log.add(_entry(confidence=1.0))
    log.add(_entry(confidence=0.0, resource_type="Observation"))

    flagged = log.unmapped_or_flagged()
    assert len(flagged) == 1
    assert flagged[0].resource_type == "Observation"


def test_render_markdown_is_non_empty_and_readable_by_a_non_engineer():
    log = HarmonizationLog()
    log.add(_entry())
    markdown = render_markdown(log)

    assert "# Harmonization Decisions" in markdown
    assert "Total decisions logged: 1" in markdown
    assert "lookup_table:known_code_system_alias" in markdown
    assert "|" in markdown  # rendered as a table, not raw log dump


def test_render_markdown_surfaces_flagged_entries_separately():
    log = HarmonizationLog()
    log.add(_entry(confidence=0.0, resource_type="Observation", field="code.system"))
    markdown = render_markdown(log)

    assert "Flagged for Manual Review" in markdown
    assert "Flagged for manual review (confidence 0.0): 1" in markdown


def test_empty_log_renders_without_error():
    markdown = render_markdown(HarmonizationLog())
    assert "Total decisions logged: 0" in markdown
