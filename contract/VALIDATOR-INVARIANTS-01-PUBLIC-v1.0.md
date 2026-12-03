# CBAP-1 -01 validator invariants successor v1.0

Public edition.
Normative source: abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279, Sections 6, 7.1, 7.2 and 7.2.1.
This is a result-state coherence validator, NOT an artifact verifier.

## 1. Initial and positive completions

Initial state is the exact 16-field Section 6 object and reasons=[].
Every semantic field starts indeterminate, except forum_operational_status
and retrievability (not_checked); policy_freshness also stays
indeterminate. All positive completions are by whole-boundary success:

| Boundary | Complete after passing |
| --- | --- |
| B4 | notice_evidence=not_claimed |
| B6 | declared_effect=none; effect_acceptance=not_required; effect_trigger=not_applicable; effect_ordering=not_applicable; effect_application=not_applicable |
| B14 | discoverability=complete |
| B15 | selection_provenance=unilateral; binding=valid |
| B20 | pre_execution_evidence=executor_attested |
| B22 | forum_acknowledgement=valid_exact; access_binding=valid |
B22 also completes filing_window_status by the Section 7.1 timing rule
(not_open/open/closed); the validator only accepts a declared one, not
its correctness against artifact timestamps. All other boundaries P --.

## 2. Reason and negative-transition ownership

At the first failed position in boundary Bn, reasons changes once from
[] to [reason(Bn)]; all earlier whole-boundary positive completions
are preserved, and no later work is evaluated. The following table is
re-derived from -01 7.2.1, not shifted mechanically from -00:

| Boundary | First reason | Negative transition / special cases | -01 locus |
| --- | --- | --- | --- |
| B1 | verification_time_invalid | -- | -01 LF 2287: "*  *B1 verification_time_invalid:* P --; N --." |
| B2 | local_input_invalid | -- | -01 LF 2289: "*  *B2 local_input_invalid:* P --; N --." |
| B3 | outer_encoding_invalid | -- | -01 LF 2291: "*  *B3 outer_encoding_invalid:* P --; N --." |
| B4 | bundle_schema_invalid | -- | -01 LF 2301: "*  *B4 bundle_schema_invalid:* P notice_evidence = not_claimed; N --." |
| B5 | policy_set_invalid | -- | -01 LF 2305: "*  *B5 policy_set_invalid:* P --; N --." |
| B6 | cpo_invalid | P01-P07 --; P08 binding=invalid; access_binding=invalid | -01 LF 2307: "*  *B6 cpo_invalid:* P declared_effect = none, effect_acceptance =" |
| B7 | forum_acceptance_invalid | all P forum_acknowledgement=invalid | -01 LF 2314: "*  *B7 forum_acceptance_invalid:* P --; any first failed signed-" |
| B8 | authorization_invalid | all P binding=invalid | -01 LF 2317: "*  *B8 authorization_invalid:* P --; any first failed signed-object" |
| B9 | executor_verification_invalid | all P pre_execution_evidence=invalid | -01 LF 2320: "*  *B9 executor_verification_invalid:* P --; any first failed signed-" |
| B10 | execution_record_invalid | all P pre_execution_evidence=invalid | -01 LF 2323: "*  *B10 execution_record_invalid:* P --; any first failed signed-" |
| B11 | cpo_binding_mismatch | binding=invalid | -01 LF 2326: "*  *B11 cpo_binding_mismatch:* P --; N sets binding = invalid." |
| B12 | acceptance_binding_mismatch | forum_acknowledgement=invalid | -01 LF 2329: "forum_acknowledgement = invalid." |
| B13 | action_digest_mismatch | P01-P02 binding=invalid; P03-P04 pre_execution_evidence=invalid | -01 LF 2332: "6 or Authorization Artifact label 6 sets binding = invalid.  A" |
| B14 | profile_binding_mismatch | P03 binding=invalid, access_binding=invalid; P06 affected-party-discovery-uri access_binding=invalid; P08 discoverability=incomplete; P09 discoverability=complete; others -- | -01 LF 2336: "*  *B14 profile_binding_mismatch:* P discoverability = complete." |
| B15 | authorization_projection_mismatch | all P binding=invalid | -01 LF 2357: "*  *B15 authorization_projection_mismatch:* P selection_provenance =" |
| B16 | forum_terms_mismatch | P01 forum_acknowledgement=invalid_scope; P02-P03 forum_acknowledgement=invalid | -01 LF 2360: "*  *B16 forum_terms_mismatch:* P --. Accepted-digest mismatch sets" |
| B17 | authorization_digest_mismatch | all P pre_execution_evidence=invalid | -01 LF 2365: "*  *B17 authorization_digest_mismatch:* P --; N sets" |
| B18 | executor_verification_mismatch | all P pre_execution_evidence=invalid | -01 LF 2368: "*  *B18 executor_verification_mismatch:* P --; failure of either" |
| B19 | execution_record_mismatch | all P pre_execution_evidence=invalid | -01 LF 2372: "*  *B19 execution_record_mismatch:* P --; failure of either label 4" |
| B20 | executor_ordering_invalid | all P pre_execution_evidence=invalid | -01 LF 2376: "*  *B20 executor_ordering_invalid:* P pre_execution_evidence =" |
| B21 | filing_deadline_overflow | -- | -01 LF 2379: "*  *B21 filing_deadline_overflow:* P --; N --." |
| B22 | filing_horizon_invalid | P01-P03 forum_acknowledgement=invalid_scope; P06 access_binding=invalid; P04-P05 -- | -01 LF 2381: "*  *B22 filing_horizon_invalid:* P forum_acknowledgement =" |

## 3. Reachability invariants

1. A target must be one of the 96 NI v1.1 IDs. B3.P03 has no
   independently reachable negative witness after preceding conformance.
2. For negative target Bn, complete only whole boundaries < Bn, apply
   exactly one targeted negative transition, set reasons=[reason(Bn)],
   and compare all 16 fields byte-for-byte by closed field vocabulary.
   A B14.P09 failure has discoverability=complete without B14 success.
3. For every negative target filing_window_status=indeterminate.
4. For positive vectors, complete all B1-B22 boundaries and assign a
   declared not_open/open/closed filing status; reasons=[] and
   target_surface/uri_instance_kind/expected_reason must be absent/absent/null.
5. B14.P06 requires uri_instance_kind and no other target admits it.
6. A first-failure result never implies an order for the three unordered
   post-cardinality checks of B5 or an order inside a set predicate.
7. The validator never checks that artifact bytes cause the asserted
   outcome. This check remains for an independent conformance test.

## 4. v0.1 invariant clause disposition

| Prior invariant clause | Disposition | -01 literal locus | Successor behavior |
| --- | --- | --- | --- |
| C3-01 / 1 scope, result coherence not independent oracle | RETAINED | -01 LF 2282: "The following transition rules are closed.  P identifies positive" | Manifest result is checked for reachability, not computed from artifact. |
| C3-02 / 1 -00 B1-B21 source authority | CHANGED | -01 LF 1637: "Steps 1 through 22 correspond one-to-one with failure-precedence" | Pin -01, B1-B22 and NI v1.1; no -00 oracle. |
| C3-03 / 2 exact 16-field initial state plus reasons[] | RETAINED | -01 LF 1413: "Before evaluating B1, a verifier MUST initialize the result exactly" | All -01 initial fields and reasons are re-derived. |
| C3-04 / 2 field changes at most once | RETAINED | -01 LF 1446: "incomplete result.  More generally, each semantic field transitions" | Monotonic field ownership per -01. |
| C3-05 / 2 reasons [] / one element | RETAINED | -01 LF 1405: "reasons has a separate closed vocabulary.  It is [] on the positive" | Exactly one first-failure reason. |
| C3-06 / 3 forum_operational_status fixed | RETAINED | -01 LF 2393: "forum_operational_status remains not_checked, retrievability remains" | Always not_checked. |
| C3-07 / 3 retrievability fixed | RETAINED | -01 LF 2393: "forum_operational_status remains not_checked, retrievability remains" | Always not_checked. |
| C3-08 / 3 policy_freshness fixed | RETAINED | -01 LF 2394: "not_checked, and policy_freshness remains indeterminate on every" | Always indeterminate. |
| C3-09 / 4 boundary reason mapping B1-B21 | CHANGED | -01 LF 1932: "7.2.  CBAP-1 failure precedence and reason codes" | 22 boundary reasons include new B2 local_input_invalid. |
| C3-10 / 4 target_surface -> reason and reasons array | RETAINED | -01 LF 1405: "reasons has a separate closed vocabulary.  It is [] on the positive" | Use updated mapping; first-failed boundary decides. |
| C3-11 / 5 B3 notice completion | CHANGED | -01 LF 2301: "*  *B4 bundle_schema_invalid:* P notice_evidence = not_claimed; N --." | Notice is completed after successful B4. |
| C3-12 / 5 B5 declared_effect completions | CHANGED | -01 LF 2307: "*  *B6 cpo_invalid:* P declared_effect = none, effect_acceptance =" | Effect fields complete after successful B6. |
| C3-13 / 5 B13 discoverability completion | CHANGED | -01 LF 2336: "*  *B14 profile_binding_mismatch:* P discoverability = complete." | Discoverability completes after B14. |
| C3-14 / 5 B14 selection/binding completion | CHANGED | -01 LF 2357: "*  *B15 authorization_projection_mismatch:* P selection_provenance =" | Selection and binding complete after B15. |
| C3-15 / 5 B19 pre_execution_evidence completion | CHANGED | -01 LF 2376: "*  *B20 executor_ordering_invalid:* P pre_execution_evidence =" | Executor evidence completes after B20. |
| C3-16 / 5 B21 forum/access/filing completion | CHANGED | -01 LF 2381: "*  *B22 filing_horizon_invalid:* P forum_acknowledgement =" | Forum/access/filing complete after B22. |
| C3-17 / 5 no other positive completions | RETAINED | -01 LF 2282: "The following transition rules are closed.  P identifies positive" | All other B1-B22 positive transitions are --. |
| C3-18 / 6 negative B1/B2 old -> new | CHANGED | -01 LF 2287: "*  *B1 verification_time_invalid:* P --; N --." | B1 typed time, B2 local inputs, old B2 outer now B3. |
| C3-19 / 6 negative old B3/B4 -> B4/B5 | CHANGED | -01 LF 2301: "*  *B4 bundle_schema_invalid:* P notice_evidence = not_claimed; N --." | Bundle and policy reasons shift one boundary. |
| C3-20 / 6 signed-object P01-P07/P08 negative transitions | CHANGED | -01 LF 2307: "*  *B6 cpo_invalid:* P declared_effect = none, effect_acceptance =" | New signed steps B6-B10; CPO P08-only binding/access failure. |
| C3-21 / 6 cross-object B10-B21 transitions | CHANGED | -01 LF 2326: "*  *B11 cpo_binding_mismatch:* P --; N sets binding = invalid." | Re-derive B11-B22 individually; no inferred first predicate. |
| C3-22 / 7 B13.P06 URI-instance kind | CHANGED | -01 LF 2336: "*  *B14 profile_binding_mismatch:* P discoverability = complete." | Discriminator applies to B14.P06 instead. |
| C3-23 / 8 negative B13.P09 complete exception | CHANGED | -01 LF 2346: "= incomplete.  An unreferenced policy digest sets discoverability" | B14.P09 still completes discoverability on negative path. |
| C3-24 / 9 earlier positive completions then one failure | RETAINED | -01 LF 2269: "a predicate order is defined, or to the failing boundary where none" | Reachability uses strict earlier whole-boundary completions. |
| C3-25 / 9 a B21 negative never completes filing | CHANGED | -01 LF 2381: "*  *B22 filing_horizon_invalid:* P forum_acknowledgement =" | B22 positive-only completion; all negative filing indeterminate. |
| C3-26 / 10 positive result state fixed except filing classification | RETAINED | -01 LF 1391: "filing_window_status is derived by step 22 of the CBAP-1 verification" | Derive fixed fields under -01, filing status from manifest only. |
| C3-27 / 11 inventory membership and vector-id prefix | CHANGED | -01 LF 1637: "Steps 1 through 22 correspond one-to-one with failure-precedence" | 96 exact NI v1.1 identifiers and shifted boundary prefixes. |
| C3-28 / 11 expected_reason equals first reason | RETAINED | -01 LF 1932: "7.2.  CBAP-1 failure precedence and reason codes" | Use 22 updated reason codes. |
| C3-29 / 11 authority digest matches declared bytes | CHANGED | -01 LF 1637: "Steps 1 through 22 correspond one-to-one with failure-precedence" | Require exact -01 TXT digest abc09260. |
| C3-30 / 11 exact artifact digest | RETAINED | -01 LF 1148: "solely because of that chronology.  Inconsistent signed bytes or" | Hash exact received artifact bytes. |
| C3-31 / 12 no artifact-byte outcome derivation | RETAINED | -01 LF 1636: "A CBAP-1 verifier performs the following closed procedure in order." | Validator cannot substitute for a verifier. |
| C3-32 / 12 no suffix taxonomy / free result values | RETAINED | -01 LF 1409: "precedence.  An implementation MAY retain additional diagnostics for" | No implementation-specific fields/reasons. |
