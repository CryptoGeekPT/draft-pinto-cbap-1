# CBAP-1 -01 negative test vectors (v2)

The purpose of this corpus is to help third parties evaluate an
implementation written from the text of CBAP-1 -01 without relying on
reference code. The text of [draft-pinto-cbap-1-01](https://datatracker.ietf.org/doc/draft-pinto-cbap-1/01/)
is the sole normative authority. A result that differs from the
expected result may indicate an implementation error or an ambiguity
in the specification. In either case, please open an issue in this
repository.

## Scope

The corpus contains 183 negative vectors and 3 positive controls,
with 186 distinct vector IDs. The negative vectors cover 95 distinct
surfaces of the verification procedure. B3.P03 has no negative vector
because the outer item re-encoding equality check cannot be the first
failure after the preceding deterministic conformance checks pass.

The 186 cases have 166 distinct input pairs (artifact and context),
with 90 distinct artifacts and 79 distinct contexts. Sixteen groups
of IDs share an input pair: 15 groups of two and one group of six.
An ID identifies a case in the plan, not a distinct input pair.

Each negative vector is built from the positive baseline so that one target
predicate is the first to fail. Of the 183, 80 change only the
verification context, 92 change only the artifact and 11 change both.
A negative vector can also fail predicates that come after its
target; its expected result is the one for the first failure.
The three positive controls use the
same bundle with different verification contexts. All three have
`filing_window_status` equal to `open`. No manifest in the corpus has
`not_open` or `closed` as its filing window status. The bundle SHA-256
is:

```
04e2ab888b7e762b90bb7057c5210b629c04f2301c6c42ef9b2f9cb5db2668b1
```

All keys are for testing only. The artifact `b3-p01-outer-too-large.cbor`
intentionally contains 8388609 bytes, one byte over the bundle size limit.

## Relation to v1

This version contains all 555 files listed in the [v1](../cbap1-01-negative-v1/)
`SHA256SUMS`, with identical bytes and relative paths, and three more
files: the artifact, context and manifest of
`b6-p07-duplicate-matching-malformed-key`. The v1 `SHA256SUMS` digest is
`3bc031133bd6c56d03ca0a15dd3dbea5575ff7b0584df78f7b590670ea8ecc36`.
The v2 `SHA256SUMS` has 558 lines: all 555 v1 lines unchanged and three
new lines.

The new vector addresses issue 8 in this repository. Its artifact is
the unchanged positive bundle. Its context starts from the base context
(the same bytes as the context of each of the 92 artifact-only vectors,
for example `b10-p08-signature-flip`) and appends one entry to `trust_set`,
which now has five entries instead of four. The added entry has the
issuer entry's role and entry-kid, but its `key-value` is a text string
where a key map is required. The expected target is `B6.P07` and the
expected reason is `cpo_invalid`. The -01 requires the verifier to
"count all matching occurrences without prefiltering the entry's key-value,
require exactly one" (Section 7.1, predicate P07).

The v1 vector `b6-p07-duplicate-matching-trust` instead appends a second
well-formed entry in the same position.

In a check performed for this corpus, a verifier modified to discard
entries with inadmissible `key-value` before counting returned the
expected result for the other 185 cases and reported no failure for
this case. Only that variant was tested.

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
  - `uri_instance_kind`: present only in the eight B14.P06 vectors;
    it distinguishes an affected-party discovery URI from another
    required URI, which have different results.

The surface inventory for the -01 is not yet in this repository.
The inventory under `authority/` was derived from the -00 text;
labels of the same form there belong to the -00 procedure and do
not define the labels used here.

`SHA256SUMS` lists the SHA-256 digests of the 558 artifact, context and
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
value. Require all 558 listed files to match. Do not normalize line
endings or reserialize the JSON or CBOR files when checking integrity.

The SHA-256 of `SHA256SUMS` itself is:

```
025db6368d7ade4e53cbe15d41226b19786a0c06da9c4b78e678150fdc6bb79a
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

Two independent constructions regenerated all 186 cases from scratch
and produced identical bytes in all 559 files. Each vector was then
independently checked against the text of the -01 for its first failure
boundary (where applicable), reason and structured result.

This corpus does not establish that the specification is correct or
free of ambiguity, or claim coverage beyond the 95 negative surfaces.
