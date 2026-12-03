# CBAP-1 Normative Surface Inventory v1.1

Date: 19 November 2026
State: DERIVED INVENTORY / PUBLIC EDITION

## 1. Authority and scope

Normative authority: draft-pinto-cbap-1-01, published TXT.
SHA-256: abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279
Size: 132287 bytes.

Historical predecessor: draft-pinto-cbap-1-00 TXT, SHA-256
98994fbbe5c45981711c0da1464b290ac34410dc51918a78182bb8ad5bf57114
Historical public inventory v1.0 SHA-256:
93d9f72feff872453b8fac8723dadd68a519860c0c1df17cdeaa1b043ed35a18
Historical predecessor surface count: 88.

This inventory derives ordered verification predicates from Sections 7.1
and 7.2.1 and their normative cross-references in the published -01.
It does not modify the draft. When this inventory and the published TXT
differ, the published TXT controls. No historical identifiers are
silently carried across the new B2. This inventory is not a capability
claim.

## 2. Counting rules

A surface is one normative predicate position in the closed ordered
verification procedure; it is not a count of negative test cases.

1. Distinct comparisons or requirements enumerated as separate
   obligations have separate positions.
2. One stated obligation over an ordered set or one chained expression
   keeps one identifier, with named cases and normative instance order.
3. Structured-result transitions annotate positions and do not
   create extra predicate identifiers.
4. The signed-object steps B6-B10 each contain exactly eight ordered
   pipeline positions P01-P08. Internal signature or trust checks
   remain cases of their P07 or P08 position, not extra surfaces.
5. Positive-only derivations after all predicates pass are annotations
   and do not create additional negative surfaces.
6. New B2 has eight distinct validation positions under the same
   historical rule (ATP, trust sequence, and six ordered per-entry
   requirements). An unknown text-string role alone is a valid case;
   no closed-role predicate is introduced.
7. Unordered predicates and unordered subconditions do not get an
   invented first-failure ordering. First-failure boundary and the
   closed semantic-field transitions still apply.

## 3. Normative surface inventory

### B1 - verification_time_invalid [1]

**B1.P01 - typed external verification-time input**

Require a typed integer at the verifier boundary in the inclusive unsigned
64-bit range 0..18446744073709551615, without text parsing or coercion.

Named negative cases:

- text including "5" (no textual grammar is admitted at B1);
- non-integer type;
- negative integer;
- integer exceeding the unsigned 64-bit range.

B1 has P -- and N --. Failure returns verification_time_invalid before
B2 is evaluated and before any received bundle byte is consumed.

### B2 - local_input_invalid [8]

The expected Authorization Trust Profile digest (ATP) and the local trust
set are verifier-local abstract values, separately supplied before any
bundle byte is consumed. The order below is normative for the first
failure, including entries examined from index zero upward. Within a
trust entry each predicate completes before the next is attempted.

**B2.P01 - required opaque ATP digest**

Require the local expected ATP to be present and to be a byte string of
exactly 32 bytes. Named negative cases are absence, non-bstr type, and
bstr length other than 32. No derivation or coercion is performed.

**B2.P02 - required ordered local trust sequence**

Require the trust set to be present and to be an ordered sequence.
Absence or non-sequence type fails. An explicitly empty sequence passes
B2 and may later cause zero-matches in signed-object trust resolution.
Sequence order is used only for B2 first-failure attribution, not to
alter role/kid matching or cardinality after B2 passes.

**B2.P03 - trust entry is a map**

Visit entries in increasing index order. Each entry MUST be a map;
a non-map entry fails before examination of any of its members.

**B2.P04 - closed trust-entry member set**

Reject an entry containing any member outside role, entry-kid,
key-value, and optional forum-id-authorization. Unknown members fail
before checking required member presence or types.

**B2.P05 - role presence and text-string type**

Require role to be present and a text string. An unknown role value
that is nevertheless a text string does not fail B2 solely because
its role is unrecognized; it cannot match a required signing role.

**B2.P06 - entry-kid presence and byte-string type**

Require entry-kid to be present and a byte string. Match semantics,
including exact byte comparison, are determined later at P07.

**B2.P07 - key-value presence**

Require key-value to be present, with its value opaque at B2. Do not
parse a COSE_Key, filter unusable keys, or resolve any signature key
at B2. Missing key-value fails B2.P07.

**B2.P08 - forum-id-authorization role, type, cardinality**

If role is exactly the UTF-8 bytes of forum-role, the forum-id-
authorization member MAY be absent; if present it MUST contain exactly
one text-string value. For every other role, presence is invalid,
including otherwise unknown text-string roles. No wildcard, prefix,
pattern or normalization semantics are introduced. Cardinality and
member-type defects fail here; all failures in this predicate are treated as B2 local-input failures.

The per-entry order is P03, P04, P05, P06, P07, P08. After one entry
passes all six, the next entry is visited. The top-level order is
P01, P02, and then the ordered entries. A first failure stops B2
with reason local_input_invalid and no semantic-field transition.
B2 has P -- and N --. B1 outranks B2. B2 outranks every bundle-byte
boundary B3 through B22. No CBAP-1 numeric resource ceiling is created
for local inputs; operational resource failure MUST NOT truncate,
sample or partially process them and continue, and yields no structured
result unless a B1/B2 reason was deterministically established first.

### B3 - outer_encoding_invalid [3]

**B3.P01 - complete received bundle size**

Require the complete received bundle to be no larger than MAX_BUNDLE_BYTES.

**B3.P02 - outer-item decoding and Core CBOR conformance**

Decode exactly one outer CBOR item under the Section 5.1 rules and require
complete input consumption.

Named cases include:

- truncated input;
- trailing input;
- indefinite-length encoding;
- non-shortest or non-preferred integer/length encoding;
- duplicate map key;
- non-deterministic map ordering;
- every outer CBOR tag, including tag 18;
- forbidden float;
- simple values other than false, true, and null;
- invalid UTF-8;
- declared-length/cursor arithmetic failure;
- MAX_BSTR_BYTES;
- MAX_TSTR_UTF8_BYTES;
- MAX_COLLECTION_MEMBERS;
- MAX_NESTING_DEPTH.

False, true and null are permitted at the generic CBOR layer, but a
wrong type against a required closed CDDL member fails at B4. An
otherwise deterministic text-string bundle-member label likewise fails
at B4 closed-schema validation, not at B3. An outer array declaring
65 or more policy-pair elements fails at B3 MAX_COLLECTION_MEMBERS.
MAX_POLICY_PAIRS = 5 is evaluated only at B5.

The resource ceilings are instances of this decoding obligation and do not
create additional surface identifiers.

**B3.P03 - deterministic re-encoding equality**

Re-encode the decoded outer item under Section 5.1 and require byte-for-byte
equality with the received outer item.

This is a required confirmation after complete outer-item deterministic
conformance. The negative branch is normatively unreachable independently:
no received bundle can first fail only this equality after all preceding
outer-item conformance requirements have passed (issue #4).

Negative structured-result transition for B3.P01 through B3.P03: none.
B3 has P -- and N --. All these checks follow successful B1 and B2.

### B4 - bundle_schema_invalid [5]

**B4.P01 - closed outer bundle schema**

Require the outer item to conform to the closed `cbap1-bundle` schema.

Named cases:

- unsupported profile version;
- missing required member;
- unknown member;
- wrong required-member type;
- text-string or otherwise non-unsigned-integer bundle member label;
- unsigned-integer label not admitted by the closed CDDL.

**B4.P02 - policy-set non-empty cardinality**

Require bundle member 8 to be a non-empty array.

**B4.P03 - exact policy-pair shape**

Require every member-8 item to be exactly a two-element
`[digest, policy-bytes]` pair.

**B4.P04 - policy digest width**

Require each policy digest to be a 32-byte byte string.

**B4.P05 - policy bytes type**

Require each policy value to be a byte string.

Negative structured-result transition for B4.P01 through B4.P05: none.
The complete member-8 CDDL constraints belong here, not B5.
B4 has N -- and its whole-boundary P assigns notice_evidence.

Positive completion annotation:

    notice_evidence = not_claimed

### B5 - policy_set_invalid [4]

**B5.P01 - policy-set upper bound**

Require policy-set cardinality to be no greater than
MAX_POLICY_PAIRS = 5, after the B3 generic ceiling and B4 closed schema.
An otherwise valid array with 6..64 pairs first fails at B5;
65+ declared array members already fail B3.

**B5.P02 - profile-defined ordering**

Require the policy digests in nondecreasing bytewise order. Equal
adjacent digests satisfy ordering and are checked by B5.P03.

**B5.P03 - digest uniqueness**

Require no duplicate policy digest, independently of nondecreasing
ordering. B5.P02 through B5.P04 have no normative relative evaluation
order; no first-failed predicate among simultaneous failures is invented.

**B5.P04 - digest integrity**

Require each carried digest to equal SHA-256 of its associated policy bytes.

Negative structured-result transition: none. B5 has P -- and N --.

The B4 member-8 schema predicates are not re-counted at B5.

## 4. Signed-object pipeline surfaces


Each of B6 through B10 contains the same eight ordered normative predicate
positions. Every position has a separate first-failure target even when a
position contains several internally ordered cases. A signer-specific
negative transition follows the current signed-object boundary only.

**P01 - complete tagged COSE_Sign1 encoding**

Decode exactly one complete tagged COSE_Sign1 CBOR item consuming the
entire received bundle-member bstr, including no trailing bytes; apply
resource ceilings and Core Deterministic CBOR. The one required outermost
CBOR tag is 18. Missing, foreign, nested, or repeated tags, including
all other tag occurrences in the decoded signed item, fail P01 (N1).

**P02 - COSE_Sign1 shape and outer header constraints**

Validate the tagged COSE_Sign1 four-element shape, embedded payload,
protected-header type, empty unprotected map, and the exactly 64-byte
received signature. A shape or signature-length failure precedes P07/P08.

**P03 - protected-header bytes**

Decode exactly one protected-header CBOR map consuming all bytes of the
protected-header bstr, applying its resource ceilings, deterministic
encoding rules, and exact required protected headers. A tag occurrence
or trailing CBOR bytes fails P03, not a later digest comparison (N1).

**P04 - payload bytes**

Decode exactly one embedded payload CBOR item consuming all bytes of the
payload bstr, with resource ceilings and deterministic encoding. A tag
occurrence or trailing CBOR bytes fails P04 (N1).

**P05 - closed payload schema**

Require the payload to satisfy its closed CDDL entry rule, fixed values,
cardinalities, supported profile version and object type. CDDL failure
occurs at P05 before any later cross-object comparison.

**P06 - protected kid / payload key-id equality**

Require exact protected kid bstr = UTF-8 of payload key-id (no
normalization): CPO member 6, Exact Forum Acceptance member 9,
Authorization Artifact member 4, Executor Verification member 10,
and Execution Record member 10. This is P06, before P07.

**P07 - trust resolution and resolved-key usage restriction**

Match each trust entry by exact role and entry-kid bytes to the protected
kid. Count ALL matching occurrences, including duplicates, and require
exactly one BEFORE inspecting key-value. COSE_Key label-2 kid and
key_ops are ignored for entry resolution; no COSE_KeySet prefiltering.
Only the uniquely selected entry must have a structurally admissible
COSE_Key: kty = 1, crv = 6, x a 32-byte bstr, and alg = -19 when
present. Structural defects fail P07, including missing x, incorrect
type or length, after the cardinality decision (issue #3).

**P08 - signature verification**

Verify the Ed25519 signature over exact received protected-header and
payload bytes and empty external AAD. The six ordered subconditions
of Section 5.2 are: (1) A = resolved x decodes canonically per
RFC 8032 Section 5.1.3; (2) R = first 32 signature bytes decodes
canonically; (3) S = last 32 signature bytes as little-endian integer
satisfies 0 <= S < L without modular reduction; (4) A is non-identity
and in the prime-order subgroup; (5) R likewise is non-identity and
in the prime-order subgroup; (6) the uncofactored equation
[S]B = R + [k]A holds. First failure stops P08; there is no separate
surface for its six internally ordered subconditions (issue #3).

The resulting surface identifiers are:

    B6.P01 .. B6.P08   CPO
    B7.P01 .. B7.P08   Exact Forum Acceptance
    B8.P01 .. B8.P08   Authorization Artifact
    B9.P01 .. B9.P08   Executor Verification
    B10.P01 .. B10.P08   Execution Record

This contributes 40 surfaces.

Structured-result transition annotations:

B6:

- B6.P01 through B6.P07 failure: no transition;
- B6.P08 failure:
  - `binding = invalid`;
  - `access_binding = invalid`;
- whole-boundary success:
  - `declared_effect = none`;
  - `effect_acceptance = not_required`;
  - `effect_trigger = not_applicable`;
  - `effect_ordering = not_applicable`;
  - `effect_application = not_applicable`.

B7:

- any B7.P01 through B7.P08 failure:
  - `forum_acknowledgement = invalid`.

B8:

- any B8.P01 through B8.P08 failure:
  - `binding = invalid`.

B9:

- any B9.P01 through B9.P08 failure:
  - `pre_execution_evidence = invalid`.

B10:

- any B10.P01 through B10.P08 failure:
  - `pre_execution_evidence = invalid`.

### B11 - cpo_binding_mismatch [1]

**B11.P01 - signed CPO digest binding**

Require SHA-256 of the complete signed CPO to equal the CPO digest carried by
the Authorization Artifact.

Negative transition:

    binding = invalid

### B12 - acceptance_binding_mismatch [1]

**B12.P01 - signed Exact Forum Acceptance digest binding**

Require SHA-256 of the complete signed Exact Forum Acceptance to equal the
acceptance reference carried by the CPO.

Negative transition:

    forum_acknowledgement = invalid

### B13 - action_digest_mismatch [4]

Evaluate the following comparisons in normative order.

**B13.P01 - action digest / CPO terms**

Require the recomputed action digest to equal the CPO terms action digest.

**B13.P02 - action digest / Authorization Artifact**

Require the recomputed action digest to equal the Authorization Artifact
action digest.

**B13.P03 - action digest / Executor Verification**

Require the recomputed action digest to equal the Executor Verification
action digest.

**B13.P04 - action digest / Execution Record**

Require the recomputed action digest to equal the Execution Record action
digest.

Transition grouping:

- B13.P01 or B13.P02 failure:
  - `binding = invalid`;
- B13.P03 or B13.P04 failure:
  - `pre_execution_evidence = invalid`.

The shared transitions do not merge the four predicate identifiers.

### B14 - profile_binding_mismatch [9]

**B14.P01 - ABP identifier**

Require the CPO terms ABP identifier to equal the expected CBAP-1 ABP
identifier.

**B14.P02 - Authorization Trust Profile identifier**

Require direct byte-for-byte equality between CPO terms label 3 and
the exact opaque 32-byte expected Authorization Trust Profile digest
supplied at B2.P01. No ATP derivation is performed.

**B14.P03 - CPO signer / authorization-issuer key-id**

Require the CPO signer key-id to equal the CPO terms
authorization-issuer key-id.

Negative transition:

- `binding = invalid`;
- `access_binding = invalid`.

**B14.P04 - authorization validity interval order**

Require CPO terms member 5 only: terms[5][0] (not-before) <=
terms[5][1] (not-after). The Authorization Artifact validity members
are not operands at B14.P04.

**B14.P05 - filing-window duration range**

Require the CPO filing-window duration to be 1..2^64-1. The zero
case is an independently reachable failure; the upper limit is not
independently reachable after signed-payload CDDL validation.

**B14.P06 - required HTTPS URI conformance**

Require all required HTTPS URIs to conform.

Ordered instances:

1. forum-id;
2. submission-endpoint;
3. Standing Policy URI;
4. procedure URI;
5. selection-policy URI;
6. each affected-party discovery-uri in increasing index order;
7. Exact Forum Acceptance submission-receipt-profile URI;
8. Exact Forum Acceptance withdrawal-policy URI.

Instance-specific transition:

- failure of an affected-party discovery-uri instance:
  - `access_binding = invalid`;
- failure of any other B14.P06 instance:
  - no transition.

The ordered URI instances do not create additional surface identifiers.

**B14.P07 - forum key-id UTF-8 width**

Require the CPO terms forum key-id to encode as 1 through 64 UTF-8 bytes.

**B14.P08 - referenced policy presence**

Require every digest from the referenced-policy set in CPO terms
labels 8, 9, and 12 and Exact Forum Acceptance labels 6 and 7 to be
present in bundle member 8. This is one set-quantified predicate with
no normative first member among missing digests.

Negative transition:

    discoverability = incomplete

**B14.P09 - absence of unreferenced policies**

Require bundle member 8 to contain no policy digest outside the
referenced-policy set. This is distinct from B14.P08 and occurs after
it in the stated step-14 sequence.

Negative transition:

    discoverability = complete

Whole-boundary positive transition:

    discoverability = complete

### B15 - authorization_projection_mismatch [3]

**B15.P01 - authorization identifier projection**

Require the Authorization Artifact authorization identifier to equal the CPO
terms authorization identifier.

**B15.P02 - issuer key-id projection**

Require the Authorization Artifact issuer key-id to equal the CPO terms
authorization-issuer key-id.

**B15.P03 - validity projection**

Require Authorization Artifact member 7 = CPO terms[5][0] and
Authorization Artifact member 8 = CPO terms[5][1], respectively.
No B14 validity-order check is transferred to this projection.

Named cases:

- `not-before`;
- `not-after`.

Any negative outcome:

    binding = invalid

Whole-boundary positive transition:

- `selection_provenance = unilateral`;
- `binding = valid`.

### B16 - forum_terms_mismatch [3]

**B16.P01 - accepted forum_terms digest**

Require the accepted `forum_terms` digest to equal the exact Section 5.4
projection digest.

Negative transition:

    forum_acknowledgement = invalid_scope

**B16.P02 - Exact Forum Acceptance signer key-id**

Require the Exact Forum Acceptance signer key-id to equal the CPO terms forum
key-id.

Negative transition:

    forum_acknowledgement = invalid

**B16.P03 - forum-id authorization**

Require the trust entry uniquely resolved at B7.P07 to contain
forum-id-authorization with exact byte-for-byte UTF-8 equality to
CPO terms forum-id. Absence or any difference fails; no wildcard,
pattern, prefix, or normalization is applied.

Negative transition:

    forum_acknowledgement = invalid

### B17 - authorization_digest_mismatch [2]

**B17.P01 - Authorization Artifact digest / Executor Verification**

Require SHA-256 of the complete signed Authorization Artifact to equal the
digest carried by the Executor Verification.

**B17.P02 - Authorization Artifact digest / Execution Record**

Require the same Authorization Artifact digest to equal the digest carried by
the Execution Record.

Either negative outcome:

    pre_execution_evidence = invalid

### B18 - executor_verification_mismatch [2]

**B18.P01 - Executor Verification authorization identifier**

Require the Executor Verification authorization identifier to equal the bound
authorization identifier.

**B18.P02 - Executor Verification CPO digest**

Require the Executor Verification CPO digest to equal the bound CPO digest.

Either negative outcome:

    pre_execution_evidence = invalid

### B19 - execution_record_mismatch [2]

**B19.P01 - Execution Record Executor Verification digest**

Require the Execution Record to carry the digest of the complete signed
Executor Verification.

**B19.P02 - Execution Record authorization identifier**

Require the Execution Record authorization identifier to equal the bound
authorization identifier.

Either negative outcome:

    pre_execution_evidence = invalid

### B20 - executor_ordering_invalid [1]

**B20.P01 - executor temporal ordering chain**

Require the single normative ordering expression using CPO terms
member 5 for not-before and not-after, after the B15 projection:

    not-before <= verified-at <= executed-at <= not-after

Named failure cases:

- `not-before > verified-at`;
- `verified-at > executed-at`;
- `executed-at > not-after`.

The three comparisons are cases of one chained normative expression and do
not create separate surface identifiers.

Any negative outcome:

    pre_execution_evidence = invalid

Whole-boundary positive transition:

    pre_execution_evidence = executor_attested

### B21 - filing_deadline_overflow [1]

**B21.P01 - checked filing-deadline arithmetic**

Compute:

    filing_deadline = executed-at + duration-seconds

and require the result to be representable using checked unsigned arithmetic.

Negative structured-result transition: none.

### B22 - filing_horizon_invalid [6]

**B22.P01 - acceptance signed-at horizon**

Require Exact Forum Acceptance `signed-at <= not-before`.

Negative transition:

    forum_acknowledgement = invalid_scope

**B22.P02 - acceptance valid-from horizon**

Require Exact Forum Acceptance `valid-from <= not-before`.

Negative transition:

    forum_acknowledgement = invalid_scope

**B22.P03 - acceptance valid-until horizon**

Require Exact Forum Acceptance `valid-until >= filing_deadline`.

Negative transition:

    forum_acknowledgement = invalid_scope

**B22.P04 - CPO issued-at horizon**

Require CPO `issued-at <= verified-at`.

Negative transition: none.

**B22.P05 - CPO expires-at horizon**

Require CPO `expires-at >= filing_deadline`.

Negative transition: none.

**B22.P06 - affected-party access horizon**

Require at least one declared affected-party access method with
`available-until >= filing_deadline`.

Negative transition:

    access_binding = invalid

Whole-boundary positive transitions (atomic only after all six
B22 predicates pass; no completion after a mere earlier subset):

- `forum_acknowledgement = valid_exact`;
- `access_binding = valid`;
- derive `filing_window_status`:
  - `not_open` if `verification_time < executed-at`;
  - `open` if `executed-at <= verification_time < filing_deadline`;
  - `closed` if `verification_time >= filing_deadline`.

No additional rejection occurs solely because verification_time is
earlier than executed-at. If all B22 predicates pass it yields
filing_window_status = not_open and reasons = []. No hidden clock-skew
or external clock-authority predicate is created. The
filing-window-status derivation is positive-only, not a seventh B22
negative predicate surface.

## 5. Surface count

    B1       1
    B2       8
    B3       3
    B4       5
    B5       4
    B6       8
    B7       8
    B8       8
    B9       8
    B10      8
    B11      1
    B12      1
    B13      4
    B14      9
    B15      3
    B16      3
    B17      2
    B18      2
    B19      2
    B20      1
    B21      1
    B22      6

    TOTAL    96

## 6. Interpretation notes

N1. An instance within a policy array, local trust sequence, or ordered
URI list is a test case, not automatically a new predicate identifier.
The B2 entries are visited by index only for B2 first-failure
attribution; no entry-order semantics are imported into P07.

N2. The B3.P03 re-encoding confirmation remains mandatory but has no
independently reachable negative witness after the complete preceding
deterministic-conformance checks pass (issue #4).

N3. B5.P02 ordering is nondecreasing, and B5.P03 independently prohibits
repetition. B5.P02 through P04 lack a normative relative order, so the
reason remains B5 if several of them fail (issue #6).

N4. B2 validates a required local-input shape. P07 later examines the
uniquely selected COSE_Key structure; P08 performs the cryptographic
subconditions, including Ed25519 point decoding. B2 is not a key
prefilter (issue #3).

N5. Construction chronology, post-authorization substitution history,
clock skew policy, and externally observed delivery are not additional
CBAP-1 verifier predicates (issue #7).

N6. All signed-artifact digests use exact complete received tagged
COSE_Sign1 bytes. Action and policy hashes use supplied bytes, and the
forum_terms digest uses the defined deterministic domain-separated
projection; do not replace these distinct digest inputs by a universal
COSE_Sign1 rule.

N7. Positive completions are recorded at their assigned boundaries.
In particular, B22's grouped forum_acknowledgement, access_binding
and filing_window_status completion occurs only after all of B22 passes.
Predicate-specific negative transitions remain separate (issue #2).

N8. Neither the 88 historical identifiers nor downstream historical
coverage properties transfer automatically to the -01 inventory.

## 7. Intended downstream use

NI v1.1 identifies predicate positions in the -01 text. It creates no
implementation, verification or corpus coverage claims.
