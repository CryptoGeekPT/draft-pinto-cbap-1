"""C4: synthetic schema instances only; no corpus vectors or expected results."""
from __future__ import annotations
import json
from pathlib import Path
import sys
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "src"))
from cbap1_validator_01_v1 import CorpusValidator, reachable_result, SURFACES, REASONS, repeated_vector_ids


def run() -> int:
    cv = CorpusValidator(ROOT)
    cases = json.loads((ROOT / "tests/schema-cases-01-v1.0.json").read_text("ascii"))
    accepted = rejected = 0
    for case in cases:
        assert not cv.check_context(case["accept"]), (case["id"], "admissible typed form rejected")
        accepted += 1
        assert cv.check_context(case["reject"]), (case["id"], "bad transport shape accepted")
        rejected += 1
    assert len(set(c["id"] for c in cases)) == len(cases)
    # Structural schema definitions: test reason vocabulary and surface set
    # without instantiating or publishing a vector manifest.
    reason_schema = cv.manifest_schema.schema["$defs"]["reason_code"]
    for reason in REASONS:
        assert Draft202012Validator(reason_schema).is_valid(reason)
    assert not Draft202012Validator(reason_schema).is_valid("local_input_invalid_extra")
    assert len(SURFACES) == 96
    assert set(cv.manifest_schema.schema["properties"]["target_surface"]["enum"]) == SURFACES
    # Derivation tests do not assert any artifact causes a failure.
    for surface in SURFACES:
        if surface == "B3.P03":
            try:
                reachable_result(surface)
            except ValueError:
                pass
            else:
                raise AssertionError("unreachable negative accepted")
            continue
        result = reachable_result(surface, "affected-party-discovery-uri" if surface == "B14.P06" else None)
        assert len(result) == 17
        assert len(result["reasons"]) == 1
        assert result["filing_window_status"] == "indeterminate"
    for filing in ("not_open", "open", "closed"):
        state = reachable_result(None, positive_filing=filing)
        assert state["reasons"] == []
        assert state["filing_window_status"] == filing
    assert repeated_vector_ids(["b1-p01-a", "b2-p01-b"]) == ()
    assert repeated_vector_ids(["b1-p01-a", "b2-p01-b", "b1-p01-a"]) == ("b1-p01-a",)
    # Generation-only key-file syntax checks; no keys are generated or used.
    assert not cv.check_test_keys({"test_only": True, "keys": []})
    assert cv.check_test_keys({"test_only": False, "keys": []})
    assert cv.check_test_keys({"test_only": True, "keys": [], "invalid": True})
    # Verify envelope schema rejects missing mandatory keys without an
    # instance carrying any expected verification result.
    assert not cv.manifest_schema.is_valid({"vector_id": "synthetic"})
    print("C4_CONTEXT_SCHEMA_ADMISSIBLE=%d" % accepted)
    print("C4_TRANSPORT_SCHEMA_REJECTED=%d" % rejected)
    print("C4_REASON_VOCABULARY=%d" % len(REASONS))
    print("C4_SURFACES=%d" % len(SURFACES))
    print("C4_REACHABLE_NEGATIVE_STATES=95")
    print("C4_UNREACHABLE_NEGATIVE_STATES=1")
    print("C4_KEY_SCHEMA_CHECKS=3")
    print("C4_GLOBAL_VECTOR_ID_CHECK=PASS")
    print("C4_RESULT=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
