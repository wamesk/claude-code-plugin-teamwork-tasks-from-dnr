"""Tests for the short tasklist description (no appended AC summary since 1.9.0)."""
import json

import description_summary
import json_to_md
import json_to_xlsx
import validate_json


def test_description_is_passed_through_unchanged():
    tl = {"description": "Krátky popis.\n• a\n• b  \n", "tasks": [
        {"name": "1.1 x", "priority": "High", "acceptance_criteria": ["AC should not leak"]}]}
    out = description_summary.append_summary_to_description(tl, language="sk")
    assert out == "Krátky popis.\n• a\n• b"
    assert "AC should not leak" not in out


def test_no_summary_block_in_md(expected_plan):
    md = json_to_md.render(expected_plan)
    assert "Sumár akceptačných kritérií" not in md


def test_no_summary_block_in_xlsx(expected_plan, tmp_path):
    import zipfile
    out = tmp_path / "out.xlsx"
    json_to_xlsx.write(expected_plan, out)
    with zipfile.ZipFile(out) as z:
        shared = z.read("xl/sharedStrings.xml").decode("utf-8")
    assert "Sumár akceptačných kritérií" not in shared


def test_fixture_tasklist_descriptions_are_short_and_plain(expected_plan):
    for tl in expected_plan["tasklists"]:
        assert "**" not in tl["description"]
        assert len(tl["description"]) <= 4000


def test_validator_rejects_long_tasklist_description(expected_plan, schema):
    plan = json.loads(json.dumps(expected_plan))
    plan["tasklists"][0]["description"] = "x" * 4001
    ok, errors = validate_json.validate_plan(plan, schema)
    assert not ok
    assert any("above maximum" in e for e in errors)
