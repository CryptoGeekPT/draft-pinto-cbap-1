# Representation decisions, CBAP-1 -01 v1.0

Public edition. No new normative verification choices were made.
The -01 local inputs are abstract values without a prescribed wire
representation. The table distinguishes corpus presentation from the
normative verifier boundary and states why no first-reason/result value
changes.

| ID | Corpus-only choice | -01 literal locus | No expected-result change |
| --- | --- | --- | --- |
| R1 | JSON with tagged abstract kinds, not CBOR serialized local inputs | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | Each kind exactly identifies the intended abstract value; native adapters cannot reinterpret it. |
| R2 | absence represented by omitted top-level property; null as kind=null | -01 LF 1188: "Absence means that no value is supplied; null or any other" | B1 and B2 can distinguish missing from present wrong type. |
| R3 | integer as canonical signed decimal INSIDE kind=integer | -01 LF 1293: "The CBAP-1 verification-time input MUST reach the verifier boundary" | The integer type comes from the kind, not from parsing a tstr; kind=tstr with "5" remains text. |
| R4 | byte string lowercase even-length hex, arbitrary length | -01 LF 1163: "trusted local policy as an exact opaque 32-byte digest;" | Exact bytes and width preserved; B2 and P07 impose normative lengths. |
| R5 | text string as exact Unicode scalar text with UTF-8 validation | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | No case folding, percent or Unicode normalization. |
| R6 | ordered trust set as kind=sequence with items in index order | -01 LF 1667: "sequence is valid).  Then visit trust entries from index zero" | B2 first failure sees the original index; later role/kid match cardinality is order-independent. |
| R7 | abstract maps as sequences of typed key/value pairs | -01 LF 1191: "For verifier-local input, a trust entry is a map closed to role," | Unknown member names and wrong key types survive; B2 member-check order is prescribed by text, not transport order. |
| R8 | reject duplicate identical abstract map keys as representation error | -01 LF 1183: "inputs, the terms integer, byte string, text string, sequence, and" | RFC 8949 abstract map is not a list of duplicate keys; never silently deduplicate or produce an invented CBAP-1 result. |
| R9 | key-value present with any kind; no COSE_Key decoding by schema | -01 LF 1672: "key-value be present (its value remains opaque at B2).  Finally," | B2 requires presence only; selected-key structure belongs exclusively to P07. |
| R10 | optional COSE_Key alg as integer label 3 in a typed map | -01 LF 1596: "entry's key-value, require exactly one, and only then require the" | Absent, -19 and other value remain distinct; no P07 prefilter. |
| R11 | tags/simple/float payloads retain explicit kind and exact bits | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | A wrong local-input type remains a wrong type; no numeric coercion, truncated bits or dropped data. |
| R12 | simple 20..27/31 are represented through native bool/null/undefined or floats | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | Prevent competing corpus representations of one abstract value; preserve actual type and bit patterns. |
| R13 | generated-key schema retains old generation metadata under new -01 name | -01 LF 1253: "For each signed CBAP-1 object, trust resolution matches the entry's" | It is not verifier input; signature roles in Table 2 are unchanged. |
| R14 | manifest uses exact file-byte digests without canonical JSON | -01 LF 1151: "verifier MUST hash each signed artifact from its exact received" | Hash is a corpus file identity; no semantic reserialization or digest substitution. |
| R15 | surface-prefixed vector_id and B14.P06 uri_instance_kind | -01 LF 2344: "Failure of an affected-party discovery-uri sets access_binding =" | Only corpus identifiers to select explicitly different negative field transitions; no URI inference. |
| R16 | manifest uses a closed 22-reason vocabulary and 16-field result | -01 LF 1405: "reasons has a separate closed vocabulary.  It is [] on the positive" | Direct re-derivation from -01 Sections 6 and 7.2.1; no -00 values passed as an oracle. |
| R17 | negative B3.P03 target refused by validator | -01 LF 1714: "deterministic-conformance check, re-encode that outer item under" | No independently reachable negative witness; required confirmation still exists. |
| R18 | B5 unordered predicates not ranked | -01 LF 1629: "break order.  First-failure precedence still identifies the boundary;" | Only the boundary reason and transition are normative; no subpredicate tie-break invented. |
| R19 | B22 filing classification declared in manifest, not derived by validator | -01 LF 1391: "filing_window_status is derived by step 22 of the CBAP-1 verification" | Avoid verifier work; positive values not_open/open/closed are checked for shape only. |
| R20 | JSON schema rejects only transport shape, not protocol-invalid local inputs | -01 LF 1661: "2.   Before parsing or consuming any bundle byte, validate the" | Every B2 malformed case survives to the normative first-failure boundary. |
| R21 | test fixtures use typed contexts and schema-rejection controls only | -01 LF 1661: "2.   Before parsing or consuming any bundle byte, validate the" | No signed artifact, oracle or expected verification result is included. |
| R22 | pin approved -01, NI and new contract/schema digests at startup | -01 LF 1636: "A CBAP-1 verifier performs the following closed procedure in order." | A corrupt or -00 authority refuses to load; no implicit fallback. |

The successor schema admits invalid protocol-local inputs on purpose.
The *corpus* syntax remains closed and rejects duplicated exact JSON
members, unpaired hex bytes, malformed typed wrappers and repeated
identical typed map keys. These are representation errors: they never
produce CBAP-1 reasons. The test suite does not interpret the input as
an executable CBAP-1 trace. The concrete adapter between this transport
and a native verifier is out of scope and cannot silently change any
represented type, value, presence, order or byte string.
