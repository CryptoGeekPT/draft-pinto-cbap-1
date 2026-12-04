# CBAP-1 -01 negative test vectors (v3)

The purpose of this corpus is to help third parties evaluate an
implementation written from the text of CBAP-1 -01 without relying on
reference code. The text of [draft-pinto-cbap-1-01](https://datatracker.ietf.org/doc/draft-pinto-cbap-1/01/)
is the sole normative authority. A result that differs from the
expected result may indicate an implementation error or an ambiguity
in the specification. In either case, please open an issue in this
repository.

## Scope

The corpus contains 206 negative vectors and 14 positive controls,
with 220 distinct vector IDs. The negative vectors cover 95 distinct
surfaces of the verification procedure. B3.P03 has no negative vector
because the outer item re-encoding equality check cannot be the first
failure after the preceding deterministic conformance checks pass.

The 220 cases have 200 distinct input pairs (artifact and context),
with 121 distinct artifacts and 84 distinct contexts. Sixteen groups
of IDs share an input pair: 15 groups of two and one group of six.
These are the same groups as in v2; none of the 34 new IDs shares
an input pair. An ID identifies a case in the plan, not a distinct
input pair.

Each negative vector is built from the positive baseline so that one target
predicate is the first to fail. Of the 206, 80 change only the
verification context, 113 change only the artifact and 13 change both.
A negative vector can also fail predicates that come after its
target; its expected result is the one for the first failure.
Six positive controls use the same bundle with different verification
contexts: `b2-unknown-role-unrelated`, `c2-39-unrelated-malformed-key`,
`p07-alg-absent`, `window-not-open`, `window-open-upper` and
`window-closed`. The eight URI controls use their own bundles.
Of the 14 positive controls, twelve have `filing_window_status`
equal to `open`, `window-not-open` has `not_open` and `window-closed`
has `closed`. The shared bundle SHA-256 is:

```
04e2ab888b7e762b90bb7057c5210b629c04f2301c6c42ef9b2f9cb5db2668b1
```

All keys are for testing only. The artifact `b3-p01-outer-too-large.cbor`
intentionally contains 8388609 bytes, one byte over the bundle size limit.

## Relation to v2

This version contains all 558 files listed in the
[v2](../cbap1-01-negative-v2/) `SHA256SUMS`, with identical bytes
and relative paths, and 102 more files: the artifact, context
and manifest of each of the 34 new IDs (23 negative vectors
and 11 positive controls).
The v2 `SHA256SUMS` digest is
`025db6368d7ade4e53cbe15d41226b19786a0c06da9c4b78e678150fdc6bb79a`.
The v3 `SHA256SUMS` has 660 lines: all 558 v2 lines unchanged and
102 new lines.

### Filing window

The three additional positive controls address issue 9 in this
repository. They use the unchanged positive bundle and the base
context with a different `verification_time`. The base context has
1800000300. Section 6 of the -01 defines `not_open` before
`executed-at`, `open` from `executed-at` inclusive to
`filing_deadline` exclusive, and `closed` at or after
`filing_deadline`.

| Control or baseline | verification_time | filing_window_status |
| --- | ---: | --- |
| `window-not-open` | 1800000299 | `not_open` |
| Base context | 1800000300 | `open` |
| `window-open-upper` | 1800003899 | `open` |
| `window-closed` | 1800003900 | `closed` |

The four times are one second before `executed-at`, `executed-at`,
the last second before `filing_deadline`, and `filing_deadline`,
respectively.

### Outer map limits

Two vectors address part of issue 10 in this repository.
`b4-p01-outer-map-33-pairs` extends the outer map of the positive
bundle with integer keys 9 through 33, each with value 0.
The target is `B4.P01` and the reason is `bundle_schema_invalid`:
step 4 requires the closed bundle without unknown members.
`b3-p02-outer-map-65-pairs` instead adds keys 9 through 65,
each with value 0. The target is `B3.P02` and the reason is
`outer_encoding_invalid`, because `MAX_COLLECTION_MEMBERS` is 64.

### Signature checks

Five new vectors target `B6.P08` with reason `cpo_invalid`.
Each artifact differs from the positive bundle only within the
signature of the first signed object, the CPO. In
`b6-p08-a-identity` and `b6-p08-a-mixed-order`, the context differs
from the base context only in the issuer key's `x` value.
The -01 requires six ordered subconditions in Section 5.2.
The first failing subcondition for each new vector is:

| Vector | Subcondition |
| --- | --- |
| `b6-p08-s-not-below-l` | 3 |
| `b6-p08-a-identity` | 4 |
| `b6-p08-a-mixed-order` | 4 |
| `b6-p08-r-identity` | 5 |
| `b6-p08-r-mixed-order` | 5 |

Subcondition 3 requires S to be in the range from 0 inclusive to L
exclusive. Subcondition 4 requires A to be in the prime-order
subgroup and different from the identity. Subcondition 5 requires
the same for R.

### URI checks

Each new URI case changes only the first URI of member 12 of the
CPO terms, with subsequent links to the CPO recomputed.
The 16 negative vectors `b14-p06-t1-*` correspond to the 16
Table 1 rows in the -01 marked reject. They target `B14.P06`,
with `uri_instance_kind` equal to `other-required-uri` and reason
`profile_binding_mismatch`. Seven positive controls `uri-t1-*`
correspond to the Table 1 rows marked accept.
The eighth, `uri-ipvfuture-upper-v`, uses
`https://[V1.a]/cases`, which is not in the table. The -01 uses
the IPvFuture ABNF of RFC 3986; the "v" is an ABNF literal, and
ABNF literals are case-insensitive (RFC 5234, Section 2.3).

## Files

Each vector ID has three associated files:

- `artifacts/<id>.cbor`: the exact bytes supplied as the bundle input.
- `contexts/<id>.json`: the verifier-local input values.
- `manifests/<id>.json`: the manifest for the vector. The twelve
  member names used across the manifests are:
  - `vector_id`: the vector identifier.
  - `class`: the vector class.
  - `authority` and `authority_sha256`: the draft identifier and
    the SHA-256 digest of its published text (.txt) file.
  - `artifact` and `sha256`: the artifact path and its SHA-256 digest.
  - `verification_context` and `verification_context_sha256`: the
    context path and its SHA-256 digest.
  - `expected_reason` and `expected_result`: the expected reason
    and the 17-member expected result.
  - `target_surface`: the target predicate, present only in negative
    vectors. In a label Bn.Pnn, Bn is step n of Section 7.1 and
    precedence n of Section 7.2 of the -01. Pnn identifies the
    predicate within the step, in the order stated by that step.
    For steps 6 to 10 these are predicates P01 to P08 of Section 7.1.
  - `uri_instance_kind`: present only in the 24 B14.P06 vectors;
    one has `affected-party-discovery-uri` and 23 have
    `other-required-uri`; the two kinds have different results.

The [surface inventory for the -01](../../authority/CBAP-1-NORMATIVE-SURFACE-INVENTORY-PUBLIC-v1.1.md)
defines the Bn.Pnn labels used in these manifests.

`SHA256SUMS` lists the SHA-256 digests of the 660 artifact, context and
manifest files, using paths relative to this directory. The manifest
paths `artifact` and `verification_context` are relative to the
manifest's own directory.

## Verification contexts

Section 5.5 of the -01 defines verifier-local inputs as abstract values,
not a wire format. The JSON representation below belongs to this corpus.
It is not a serialization required by CBAP-1.

The context object uses the following member names:

- `verification_time`: the verification-time input.
- `authorization_trust_profile_id`: the expected Authorization Trust
  Profile identifier.
- `trust_set`: the ordered local trust-entry sequence.

Each supplied value is represented by an object containing `kind` and
the associated members shown below. These are all the kinds used in
the supplied contexts.

| `kind` | Other members | Representation |
| --- | --- | --- |
| `bstr` | `hex` | Byte string as hexadecimal text. |
| `tstr` | `text` | Text string. |
| `integer` | `decimal` | Integer as a decimal string. |
| `bool` | `value` | JSON boolean. |
| `null` | None | Present null value. |
| `sequence` | `items` | Array of represented values, in order. |
| `map` | `entries` | Array of pairs, each with a represented `key` and `value`. |

A missing context member means that no value is supplied. A represented
null is a present value. Keep the distinction between an integer and a
text string, preserve sequence order and retain map entries as supplied.
Do not discard unexpected entries or repair invalid values before they
reach the verification boundary. Decode `hex` to bytes and `decimal`
to an exact integer without converting a `tstr` to an integer. In
particular, retain integers outside the permitted verification-time
range as integers for the boundary check, rather than wrapping them.

## Checking integrity

From this directory, read each line of `SHA256SUMS` as a SHA-256 digest,
two spaces and a relative file path. Compute SHA-256 over the raw bytes
of each listed file and compare the hexadecimal digest with the listed
value. Require all 660 listed files to match. Do not normalize line
endings or reserialize the JSON or CBOR files when checking integrity.

The SHA-256 of `SHA256SUMS` itself is:

```
6fff263f779cfdda078120f6c6146ec6f66401a9a4818851d43a858c7f55fbbd
```

## Using a vector

1. Select a manifest and locate its artifact and verification context
   using the paths in that manifest.
2. Check both input digests against the corresponding manifest fields.
3. Supply the artifact bytes and the represented local input values to
   a verifier of CBAP-1 -01, preserving types, presence and sequence
   order as described above.
4. Compare the returned reason and all members of the structured result
   with `expected_reason` and `expected_result`. For a positive control,
   `expected_reason` is null; compare the complete result as well.
5. If the result differs, report the vector ID, the observed result and
   the relevant specification text in an issue.

## Evidence and limits

Two separate constructions regenerated all 220 cases from the same
fixed plan and produced identical bytes in all 661 files. The
mutations of the 34 new cases are fixed in the plan and are the
same for both constructions. Each case was then checked against
the text of the -01 by a verifier separate from both constructions:
first failure boundary (where applicable), reason and structured
result.

This corpus does not establish that the specification is correct or
free of ambiguity, or claim coverage beyond the 95 negative surfaces.
