"""CBAP-1 -01 corpus structural validator (no artifact protocol oracle)."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any
from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent.parent
PINNED = {
    "authority/draft-pinto-cbap-1-01.txt": "abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279",
    "authority/CBAP-1-NORMATIVE-SURFACE-INVENTORY-PUBLIC-v1.1.md": "e15be3b058cdbc595ba0c4f0af3e73decf09d2056eb8f41c412c29055469bce4",
    "contract/VECTOR-CORPUS-CONTRACT-01-PUBLIC-v1.0.md": "4849e4ab1632094bf3deb07334f08ca4d2cadb2baee9360a3090a7b435881014",
    "contract/VALIDATOR-INVARIANTS-01-PUBLIC-v1.0.md": "b42b3937c3c9da11be59cdbedec2b1fd61bc56d02514a3c6646536737cd3a6c9",
    "contract/vector-manifest-01-v1.0.schema.json": "eb37725b20153e74841ef528eb97b90558d954011caf004a4ea13dc5da170a79",
    "contract/verification-context-01-v1.0.schema.json": "fff55924d710808719fbd6cc19dcc4083001f01b04752cd692455f810fa63db5",
    "contract/test-keys-01-v1.0.schema.json": "b7ded0054f17f13658c6839d940ffb722becd8fe8e3bda62563ff0d6ef63edf0",
}
REASONS = ('verification_time_invalid', 'local_input_invalid', 'outer_encoding_invalid', 'bundle_schema_invalid', 'policy_set_invalid', 'cpo_invalid', 'forum_acceptance_invalid', 'authorization_invalid', 'executor_verification_invalid', 'execution_record_invalid', 'cpo_binding_mismatch', 'acceptance_binding_mismatch', 'action_digest_mismatch', 'profile_binding_mismatch', 'authorization_projection_mismatch', 'forum_terms_mismatch', 'authorization_digest_mismatch', 'executor_verification_mismatch', 'execution_record_mismatch', 'executor_ordering_invalid', 'filing_deadline_overflow', 'filing_horizon_invalid')
SURFACES = frozenset(['B1.P01', 'B10.P01', 'B10.P02', 'B10.P03', 'B10.P04', 'B10.P05', 'B10.P06', 'B10.P07', 'B10.P08', 'B11.P01', 'B12.P01', 'B13.P01', 'B13.P02', 'B13.P03', 'B13.P04', 'B14.P01', 'B14.P02', 'B14.P03', 'B14.P04', 'B14.P05', 'B14.P06', 'B14.P07', 'B14.P08', 'B14.P09', 'B15.P01', 'B15.P02', 'B15.P03', 'B16.P01', 'B16.P02', 'B16.P03', 'B17.P01', 'B17.P02', 'B18.P01', 'B18.P02', 'B19.P01', 'B19.P02', 'B2.P01', 'B2.P02', 'B2.P03', 'B2.P04', 'B2.P05', 'B2.P06', 'B2.P07', 'B2.P08', 'B20.P01', 'B21.P01', 'B22.P01', 'B22.P02', 'B22.P03', 'B22.P04', 'B22.P05', 'B22.P06', 'B3.P01', 'B3.P02', 'B3.P03', 'B4.P01', 'B4.P02', 'B4.P03', 'B4.P04', 'B4.P05', 'B5.P01', 'B5.P02', 'B5.P03', 'B5.P04', 'B6.P01', 'B6.P02', 'B6.P03', 'B6.P04', 'B6.P05', 'B6.P06', 'B6.P07', 'B6.P08', 'B7.P01', 'B7.P02', 'B7.P03', 'B7.P04', 'B7.P05', 'B7.P06', 'B7.P07', 'B7.P08', 'B8.P01', 'B8.P02', 'B8.P03', 'B8.P04', 'B8.P05', 'B8.P06', 'B8.P07', 'B8.P08', 'B9.P01', 'B9.P02', 'B9.P03', 'B9.P04', 'B9.P05', 'B9.P06', 'B9.P07', 'B9.P08'])
INITIAL = {'binding': 'indeterminate', 'pre_execution_evidence': 'indeterminate', 'discoverability': 'indeterminate', 'forum_acknowledgement': 'indeterminate', 'forum_operational_status': 'not_checked', 'selection_provenance': 'indeterminate', 'access_binding': 'indeterminate', 'notice_evidence': 'indeterminate', 'retrievability': 'not_checked', 'filing_window_status': 'indeterminate', 'policy_freshness': 'indeterminate', 'declared_effect': 'indeterminate', 'effect_acceptance': 'indeterminate', 'effect_trigger': 'indeterminate', 'effect_ordering': 'indeterminate', 'effect_application': 'indeterminate'}
COMPLETIONS = {4: {'notice_evidence': 'not_claimed'}, 6: {'declared_effect': 'none', 'effect_acceptance': 'not_required', 'effect_trigger': 'not_applicable', 'effect_ordering': 'not_applicable', 'effect_application': 'not_applicable'}, 14: {'discoverability': 'complete'}, 15: {'selection_provenance': 'unilateral', 'binding': 'valid'}, 20: {'pre_execution_evidence': 'executor_attested'}, 22: {'forum_acknowledgement': 'valid_exact', 'access_binding': 'valid'}}

class ConfigurationError(Exception):
    pass


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def unique_members(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for name, val in pairs:
        if name in output:
            raise ValueError("duplicate JSON member")
        output[name] = val
    return output


def reject_special_constant(_value: str) -> None:
    raise ValueError("non-JSON numeric constant")


def parse_json(data: bytes) -> Any:
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_members,
                      parse_constant=reject_special_constant)


def check_value_tree(value: Any) -> None:
    """Representation integrity only, never a CBAP-1 B1/B2/P07 oracle."""
    if isinstance(value, dict):
        if value.get("kind") == "map":
            seen = set()
            for entry in value["entries"]:
                key = json.dumps(entry["key"], ensure_ascii=True, sort_keys=True,
                                 separators=(",", ":"))
                if key in seen:
                    raise ValueError("duplicate abstract map key")
                seen.add(key)
        if value.get("kind") == "tstr":
            value["text"].encode("utf-8", "strict")
        if value.get("kind") == "tag" and int(value["number"]) > 18446744073709551615:
            raise ValueError("tag number outside CBOR uint64 domain")
        for member in value.values():
            check_value_tree(member)
    elif isinstance(value, list):
        for item in value:
            check_value_tree(item)


def negative_transition(surface: str, uri_instance_kind: str | None) -> dict[str, str]:
    match = re.fullmatch(r"B(\d+)\.P(\d{2})", surface)
    if match is None or surface not in SURFACES:
        raise ValueError("surface outside frozen NI")
    b, p = map(int, match.groups())
    if b == 6 and p == 8:
        return {"binding": "invalid", "access_binding": "invalid"}
    if b in (7, 12):
        return {"forum_acknowledgement": "invalid"}
    if b in (8, 11, 15) or (b == 13 and p <= 2):
        return {"binding": "invalid"}
    if b in (9, 10, 17, 18, 19, 20) or (b == 13 and p >= 3):
        return {"pre_execution_evidence": "invalid"}
    if b == 14:
        if p == 3:
            return {"binding": "invalid", "access_binding": "invalid"}
        if p == 6 and uri_instance_kind == "affected-party-discovery-uri":
            return {"access_binding": "invalid"}
        if p == 8:
            return {"discoverability": "incomplete"}
        if p == 9:
            return {"discoverability": "complete"}
    if b == 16:
        return {"forum_acknowledgement": ("invalid_scope" if p == 1 else "invalid")}
    if b == 22:
        if p <= 3:
            return {"forum_acknowledgement": "invalid_scope"}
        if p == 6:
            return {"access_binding": "invalid"}
    return {}


def reachable_result(target_surface: str | None, uri_kind: str | None = None,
                     positive_filing: str | None = None) -> dict[str, Any]:
    state = dict(INITIAL)
    if target_surface is None:
        if positive_filing not in ("not_open", "open", "closed"):
            raise ValueError("positive requires filing classification")
        for b in sorted(COMPLETIONS):
            state.update(COMPLETIONS[b])
        state["filing_window_status"] = positive_filing
        state["reasons"] = []
        return state
    if target_surface not in SURFACES:
        raise ValueError("target not in closed NI")
    if target_surface == "B3.P03":
        raise ValueError("B3.P03 has no independent negative witness")
    b = int(target_surface.split(".")[0][1:])
    for before in sorted(COMPLETIONS):
        if before < b:
            state.update(COMPLETIONS[before])
    state.update(negative_transition(target_surface, uri_kind))
    state["reasons"] = [REASONS[b - 1]]
    return state


class CorpusValidator:
    def __init__(self, root: Path = HERE):
        self.root = Path(root)
        for relative, expected in PINNED.items():
            path = self.root / relative
            if not path.is_file() or sha256(path.read_bytes()) != expected:
                raise ConfigurationError("frozen input mismatch: " + Path(relative).name)
        try:
            manifest_schema = parse_json((self.root / "contract/vector-manifest-01-v1.0.schema.json").read_bytes())
            context_schema = parse_json((self.root / "contract/verification-context-01-v1.0.schema.json").read_bytes())
            keys_schema = parse_json((self.root / "contract/test-keys-01-v1.0.schema.json").read_bytes())
            for schema in (manifest_schema, context_schema, keys_schema):
                Draft202012Validator.check_schema(schema)
            self.manifest_schema = Draft202012Validator(manifest_schema)
            self.context_schema = Draft202012Validator(context_schema)
            self.keys_schema = Draft202012Validator(keys_schema)
        except (OSError, ValueError, RecursionError) as exc:
            raise ConfigurationError("invalid frozen schema") from exc

    def check_context(self, obj: Any) -> tuple[str, ...]:
        errs = list(self.context_schema.iter_errors(obj))
        if errs:
            return tuple("context schema: " + e.message for e in errs)
        try:
            check_value_tree(obj)
        except (UnicodeError, ValueError, RecursionError, OverflowError) as exc:
            return ("context representation: " + str(exc),)
        return ()

    def check_test_keys(self, obj: Any) -> tuple[str, ...]:
        return tuple("test-keys schema: " + e.message for e in self.keys_schema.iter_errors(obj))

    def check_manifest(self, obj: Any, artifact_root: Path,
                       context_root: Path) -> tuple[str, ...]:
        problems = list(self.manifest_schema.iter_errors(obj))
        if problems:
            return tuple("manifest schema: " + e.message for e in problems)
        errors: list[str] = []
        surface = obj.get("target_surface")
        if surface is not None:
            prefix = surface.lower().replace(".", "-") + "-"
            if not obj["vector_id"].startswith(prefix):
                errors.append("vector_id: missing target_surface prefix")
            b = int(surface.split(".")[0][1:])
            if obj["expected_reason"] != REASONS[b - 1]:
                errors.append("expected_reason: wrong first-boundary reason")
            if obj["expected_result"]["reasons"] != [obj["expected_reason"]]:
                errors.append("expected_result.reasons: wrong first-boundary reason")
        try:
            required = reachable_result(surface, obj.get("uri_instance_kind"),
                obj["expected_result"].get("filing_window_status") if surface is None else None)
            for name, needed in required.items():
                if obj["expected_result"][name] != needed:
                    errors.append("expected_result." + name + ": unreachable")
        except ValueError as exc:
            errors.append("reachability: " + str(exc))
        try:
            path = Path(artifact_root) / obj["artifact"]
            if not path.is_file() or sha256(path.read_bytes()) != obj["sha256"]:
                errors.append("artifact: exact-byte SHA-256 mismatch")
        except (OSError, ValueError):
            errors.append("artifact: unreadable")
        try:
            path = Path(context_root) / obj["verification_context"]
            if not path.is_file():
                errors.append("verification_context: missing")
            else:
                data = path.read_bytes()
                if sha256(data) != obj["verification_context_sha256"]:
                    errors.append("verification_context: exact-byte SHA-256 mismatch")
                else:
                    try:
                        errors.extend(self.check_context(parse_json(data)))
                    except (UnicodeError, ValueError, RecursionError):
                        errors.append("verification_context: invalid JSON")
        except (OSError, ValueError):
            errors.append("verification_context: unreadable")
        return tuple(errors)

    def check_manifest_file(self, manifest_path: Path, artifact_root: Path | None = None,
                            context_root: Path | None = None) -> tuple[str, ...]:
        try:
            manifest = parse_json(Path(manifest_path).read_bytes())
        except (UnicodeError, ValueError, OSError, RecursionError):
            return ("manifest: unreadable JSON",)
        base = Path(manifest_path).parent
        return self.check_manifest(manifest, artifact_root or base, context_root or base)


def repeated_vector_ids(vector_ids: list[str]) -> tuple[str, ...]:
    seen = set()
    repeated = set()
    for vector_id in vector_ids:
        if vector_id in seen:
            repeated.add(vector_id)
        seen.add(vector_id)
    return tuple(sorted(repeated))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CBAP-1 -01 corpus structural validator")
    parser.add_argument("manifests", nargs="*", type=Path)
    args = parser.parse_args(argv)
    try:
        validator = CorpusValidator()
    except ConfigurationError as exc:
        print("CONFIGURATION_ERROR " + str(exc), file=sys.stderr)
        return 2
    ids_seen: list[str] = []
    bad = False
    for file in args.manifests:
        try:
            obj = parse_json(file.read_bytes())
        except (UnicodeError, ValueError, OSError, RecursionError):
            print("INVALID " + file.name + ": unreadable JSON")
            bad = True
            continue
        vector_id = obj.get("vector_id") if isinstance(obj, dict) else None
        if isinstance(vector_id, str):
            if vector_id in ids_seen:
                print("INVALID " + file.name + ": duplicate vector_id in batch")
                bad = True
            ids_seen.append(vector_id)
        errors = validator.check_manifest_file(file)
        if errors:
            for err in errors:
                print("INVALID " + file.name + ": " + err)
            bad = True
        elif vector_id not in ids_seen[:-1]:
            print("VALID " + file.name)
    if bad:
        return 1
    if not args.manifests:
        print("CONFIGURATION_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
