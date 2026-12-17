"""C1.1: validation fails before rendering and names the offending scene IDs."""

import copy
import json
from pathlib import Path

import pytest

from vidpipe.brief import BriefError, load, validate

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
GOOD = json.loads((EXAMPLES / "demo-001.json").read_text())


def errors_for(mutate) -> list[str]:
    data = copy.deepcopy(GOOD)
    mutate(data)
    with pytest.raises(BriefError) as e:
        validate(data)
    return e.value.errors


def test_fixture_is_valid():
    b = load(EXAMPLES / "demo-001.json")
    assert [s.id for s in b.scenes] == ["s1", "s2", "s3"]
    assert b.duration == 12


def test_overlap_names_both_scenes():
    with pytest.raises(BriefError) as e:
        load(EXAMPLES / "invalid-overlap.json")
    assert any("s1" in m and "s2" in m and "overlap" in m for m in e.value.errors)


def test_duplicate_ids():
    errs = errors_for(lambda d: d["scenes"][1].update(id="s1"))
    assert any("duplicate" in m and "s1" in m for m in errs)


def test_out_of_order():
    errs = errors_for(lambda d: d["scenes"].reverse())
    assert any("out of time order" in m for m in errs)


def test_gap_reported():
    def gap(d):
        d["scenes"][1]["start"] = 5
    assert any("gap" in m for m in errors_for(gap))


def test_end_before_start():
    errs = errors_for(lambda d: d["scenes"][2].update(end=7))
    assert any("s3" in m and "end" in m for m in errs)


def test_duration_mismatch():
    errs = errors_for(lambda d: d.update(target_seconds=15))
    assert any("target_seconds" in m for m in errs)


def test_missing_fields_listed_together():
    errs = errors_for(lambda d: [d.pop("series"), d.pop("language")])
    assert "missing field 'series'" in errs and "missing field 'language'" in errs


def test_missing_file_is_actionable(tmp_path):
    with pytest.raises(BriefError, match="not found"):
        load(tmp_path / "nope.json")


def test_bad_json_is_actionable(tmp_path):
    p = tmp_path / "bad.json"
    p.write_text("{not json")
    with pytest.raises(BriefError, match="not valid JSON"):
        load(p)
