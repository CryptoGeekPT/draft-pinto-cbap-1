# CBAP-1 -01 corpus contract successor v1.0

Public edition.
Normative authority: draft-pinto-cbap-1-01 TXT SHA-256 abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279.
Public NI v1.1 SHA-256 e15be3b058cdbc595ba0c4f0af3e73decf09d2056eb8f41c412c29055469bce4.

## 1. Corpus objects and boundaries

A vector manifest identifies exact serialized artifact bytes, exact serialized
verification-context bytes, a unique vector_id and a declarative expected
result. An artifact alone is never the expected-result oracle. The -01
verifier reads local inputs as abstract typed values, not a JSON wire format.
This contract defines a reversible corpus transport representation and does
not prescribe a CBAP-1 local-input serialization. A conforming downstream
adapter MUST NOT normalize, filter, repair, coerce, omit, sort or synthesize
any represented local value; it MUST refuse an unrepresentable input rather
than invent a CBAP-1 outcome. No adapter is implemented here.

The manifest references artifact and context by path and SHA-256 of the exact
file bytes. No JSON canonicalization is defined. A different JSON spelling
of equivalent typed values is a different context file identity. Trust-set
sequence order is verification-relevant at B2 for first-failure attribution;
it is not used to alter the later P07 (role, entry-kid) match count.

### Verification-context v1.0

Three OPTIONAL top-level properties are supported, each containing a tagged
abstract value: verification_time, authorization_trust_profile_id and
trust_set. Missing member means no supplied value; present kind=null means
an actual null value. No extra top-level fields are admitted. Any local
input absent or ill-typed is still a VALID corpus representation so that B1
or B2, rather than JSON Schema, produces its mandatory protocol reason.
The ABP identifier is never caller-supplied in this context.

Each typed value has one kind: integer (canonical arbitrary-precision signed
decimal transport), bstr (lowercase even-length hexadecimal exact bytes),
tstr (Unicode scalar text), sequence (ordered array of values), map (array
of key/value value pairs), bool, null, undefined, simple, float16,
float32, float64 (exact IEEE payload bits), or tag (unsigned tag number and
one typed value). These are DATA TYPES, not CBOR wire encodings. No CBOR
serialized local input is required by -01. An adapter must transfer the
represented typed value unchanged to the verifier boundary, including
non-UTF-8 byte strings and invalid protocol types. JSON integer transport
never coerces a tstr such as "5" into integer 5.

A trust set is a sequence of map entries. Its index order is preserved.
Each map contains typed keys and typed values, allowing unknown members,
missing required members, wrong types, unknown tstr role values, and opaque
key-value contents. Required member spellings are tstr role, entry-kid,
key-value and optional forum-id-authorization. An unknown tstr role is
allowed by B2 if forum-id-authorization is absent. The key-value can be
missing or any present abstract value; after a B2-valid entry P07 counts
all matching (role, kid) occurrences before inspecting the uniquely
selected COSE_Key. A malformed key-value on a nonmatching entry is not
selected and must not change the P07 verdict. A malformed entry itself
(e.g. unknown member or missing key-value) fails at B2 even when its kid
would not match any signed object.

Trust-entry maps carry no normative member iteration order: B2 checks the
closed member set and the listed member obligations in the explicit order
of step 2, not by how the transport lists the map pairs. Repeated identical
member keys do not form a well-defined RFC 8949 abstract map and cannot be
silently deduplicated or assigned a CBAP-1 expected result. This contract
rejects such ambiguous corpus representations at the representation layer.

An explicitly empty trust sequence passes B2. A unique matching resolved
COSE_Key with incorrect kty, crv, x type/width or optional alg value fails
P07, not B2. A duplicate matching pair fails P07 before key structure;
a matching kid under another role is not a match. The opaque 32-byte ATP
is required at B2 and compared byte-for-byte to CPO terms label 3 at
B14.P02; the verifier must not derive it.

### Manifest, result and test-only keys

A manifest MUST name the authority exactly `draft-pinto-cbap-1-01` and its
exact TXT SHA-256. A negative target_surface MUST be an actual identifier
in the 96-position NI v1.1, and vector_id MUST start with the lowercased
surface followed by a hyphen, e.g. `b2-p01-`. A negative manifest declares
one of the 22 first-boundary expected_reason codes; expected_result.reasons
contains that one code. A positive manifest has no target_surface, has a
null expected_reason and empty reasons. For B14.P06 the URI-instance kind
must distinguish an affected-party discovery URI from all other required
URI occurrences. Other surfaces cannot carry that discriminator.

All 16 semantic fields plus reasons are required; no external field is
accepted. B3.P03 has NO independent negative witness after B3.P02 has
passed. It remains an inventory surface but a negative vector targeting
only B3.P03 is rejected as normatively unreachable. For B5.P02/P03/P04
no relative within-boundary first-failure order is invented. A vector
claiming a first failed surface inside an unordered joint failure must
be independently shown to isolate that surface before an expected result
may be admitted for that test.

Test-only keys are generation material, not verifier input. Their
independent schema retains public seeds, derived public-key metadata,
key_id/kid consistency and signed-object use restrictions. It does not
change P07 input semantics.

### Validator scope

The corpus validator checks schema, exact file SHA-256, the frozen -01
and NI identities, closed reason mapping and result-state reachability.
It DOES NOT parse CBAP-1 artifacts, verify signatures, derive the first
failure from artifact bytes, manufacture corpus vectors or determine the
correct filing-window classification. Positive not_open/open/closed
are structurally admissible when all -01 boundary completions passed;
which one is true is a normative oracle decision external to validation.

## 2. Predecessor v0.1 clause disposition

Each entry names one independently actionable requirement of the predecessor.
RETAINED means semantics retained after checking -01; CHANGED means the
successor representation or boundary changed; WITHDRAWN means prohibited
by -01. All quoted snippets are exact substrings of the published -01 TXT,
with line numbers delimited by LF only (form feed is not a line break).

| Prior clause / requirement | Disposition | -01 literal locus | Successor reason |
| --- | --- | --- | --- |
| C1-01 / 1 scope / manifest-context-artifact relationship | RETAINED | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | Retain three roles; only -01 authority can assign protocol outcomes. |
| C1-02 / 2 vector_id identifies an artifact+context case | RETAINED | -01 LF 1160: "receives separately:" | Distinct vectors identify a particular artifact/local-input pairing. |
| C1-03 / 2 vector_id not reusable across manifests | RETAINED | -01 LF 1160: "receives separately:" | A corpus-level uniqueness rule; identity is not inferred from a signature. |
| C1-04 / 2 same artifact plus different local context | RETAINED | -01 LF 1165: "*  a required ordered sequence of local trust entries, which MAY be" | Context is verifier-local and can change the first failure. |
| C1-05 / 2 artifact alone not an expected-result oracle | RETAINED | -01 LF 1159: "The bundle is evidence, not a trust store.  A CBAP-1 verifier" | B1/B2 and signature trust resolution depend on verifier-local values. |
| C1-06 / 3 exact artifact SHA-256 over serialized bytes | RETAINED | -01 LF 1151: "verifier MUST hash each signed artifact from its exact received" | No reconstructed bytes replace received signed bytes. |
| C1-07 / 3 context SHA-256 over exact file bytes | RETAINED | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | Corpus transport integrity, not a normative CBAP-1 digest. |
| C1-08 / 3 no JSON canonicalization and formatting can change hash | RETAINED | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | SHA-256 binds exact file bytes; never canonicalize JSON for hashing. |
| C1-09 / 3 trust_set order has no corpus verification semantics | CHANGED | -01 LF 1199: "matches a required signing role.  B2 visits entries in sequence order" | Ordered B2 visitation changes first failing entry; after B2 match cardinality is order independent. |
| C1-10 / 4 three verifier-local input categories | RETAINED | -01 LF 1162: "*  the expected Authorization Trust Profile identifier supplied by" | Keep typed time, required opaque ATP and ordered trust set. |
| C1-11 / 4 ABP is profile-derived not caller-provided | RETAINED | -01 LF 1205: "The expected CBAP-1 ABP identifier is fixed by this profile as" | Do not put expected ABP in the verifier context. |
| C1-12 / 4.1 ATP lowercase hex with unconstrained length | CHANGED | -01 LF 1163: "trusted local policy as an exact opaque 32-byte digest;" | Use optional typed abstract bstr, including absent, non-bstr and arbitrary width. |
| C1-13 / 4.1 ATP equality deferred to verifier | CHANGED | -01 LF 1209: "local policy as an exact opaque 32-byte digest.  The verifier MUST" | B2 requires bstr exactly 32; B14.P02 direct byte comparison to CPO terms 3. |
| C1-14 / 4.2 trust_set zero or more ordered entries | CHANGED | -01 LF 1165: "*  a required ordered sequence of local trust entries, which MAY be" | Optional generic typed value; sequence may be empty and is ordered at B2. |
| C1-15 / 4.2 trust_set no uniqueness constraint | RETAINED | -01 LF 1253: "For each signed CBAP-1 object, trust resolution matches the entry's" | Repeated role/kid occurrences preserved; P07 counts all matches. |
| C1-16 / 4.2 trust_set no ordering | CHANGED | -01 LF 1199: "matches a required signing role.  B2 visits entries in sequence order" | Index order controls B2 first failure only. |
| C1-17 / 4.2 entry required role/kid/cose_key | CHANGED | -01 LF 1191: "For verifier-local input, a trust entry is a map closed to role," | Entry is an abstract map; role, entry-kid and key-value are required by B2, not by corpus schema. |
| C1-18 / 4.2 closed role vocabulary | WITHDRAWN | -01 LF 1198: "text-string role without it is a valid local entry at B2 but never" | Unknown tstr roles without forum authorization pass B2. |
| C1-19 / 4.3 kid lowercase hex unrestricted width | CHANGED | -01 LF 1193: "three members are required: role is a text string, entry-kid a byte" | Represent entry-kid as optional typed bstr, including non-bstr and absent. |
| C1-20 / 4.3 entry kid matched as exact bytes | RETAINED | -01 LF 1255: "table and its entry-kid bytes to the exact protected kid.  Zero" | P07 exact role/entry-kid matching; do not decode as a string. |
| C1-21 / 4.4 closed COSE_Key object kty/crv/x/alg | CHANGED | -01 LF 1194: "string, and key-value a present value whose contents are opaque at" | B2 key-value is opaque; represent any typed value, including malformed COSE_Key maps. |
| C1-22 / 4.4 missing key members and invalid x lengths | RETAINED | -01 LF 1597: "selected COSE_Key to have kty = 1, crv = 6, a 32-byte byte-string" | P07 evaluates selected COSE_Key after exactly-one; no P07 shape prefilter. |
| C1-23 / 4.4 x is exact bytes, not an algebraic coordinate | RETAINED | -01 LF 1597: "selected COSE_Key to have kty = 1, crv = 6, a 32-byte byte-string" | For P07 and P08, preserve exact 32-byte x (or malformed bytes). |
| C1-24 / 4.5 forum authorization only on forum-role | CHANGED | -01 LF 1197: "role.  Any other role with that member is malformed at B2; an unknown" | Preserve invalid present member on non-forum roles so B2 can reject it. |
| C1-25 / 4.5 forum authorization absence means none | RETAINED | -01 LF 1279: "authorization on the resolved forum-role entry means authorization" | No implied wildcard authorization. |
| C1-26 / 4.5 exact string compare no normalization | RETAINED | -01 LF 1276: "forum-id-authorization MUST equal the exact UTF-8 bytes of the CPO" | B16.P03 uses exact UTF-8 comparison. |
| C1-27 / 4.6 verification_time canonical decimal string | CHANGED | -01 LF 1293: "The CBAP-1 verification-time input MUST reach the verifier boundary" | Use typed abstract integer wrapper; tstr "5" is separately representable and fails B1. |
| C1-28 / 4.6 integer outside unsigned range valid at schema layer | RETAINED | -01 LF 1297: "negative integer, an integer above that range, or any non-integer" | Representation accepts arbitrary integer magnitude; verifier returns B1 reason. |
| C1-29 / 4.6 non-integer not represented | CHANGED | -01 LF 1295: "including the string "5", is not a CBAP-1 integer and MUST NOT be" | Represent non-integer values explicitly to test B1 type failure. |
| C1-30 / 5 test-only seed files not verifier inputs | RETAINED | -01 LF 1160: "receives separately:" | Generation-only material remains outside local verification context. |
| C1-31 / 5.1 seed 32 bytes, no derivation from name | RETAINED | -01 LF 1601: "8.  Signature verification over the received protected and payload" | Generation metadata, no new normative input or trust semantics. |
| C1-32 / 5.2 public Ed25519 x from seed | RETAINED | -01 LF 1601: "8.  Signature verification over the received protected and payload" | Generation metadata; x used as a byte string by P07/P08. |
| C1-33 / 5.3 redundant key_id and kid_hex equality | RETAINED | -01 LF 1587: "6.  Protected kid equality (P06) to the exact UTF-8 bytes of the" | Generation consistency, distinct from entry-kid matching. |
| C1-34 / 5.4 role and used_by are generation metadata | RETAINED | -01 LF 1218: "The *CBAP-1 signed-object role table* is closed:" | Table 2 required signing roles remain the same. |
| C1-35 / 6 generation versus verification input separation | RETAINED | -01 LF 1159: "The bundle is evidence, not a trust store.  A CBAP-1 verifier" | Only artifact plus typed local context is verifier input. |
| C1-36 / 6 no mapping trust entries to artifacts | RETAINED | -01 LF 1253: "For each signed CBAP-1 object, trust resolution matches the entry's" | P07 resolves each signed object using protected kid and role. |
| C1-37 / 7 manifest v0.2 adds context file and hash | RETAINED | -01 LF 1160: "receives separately:" | Keep context reference and exact-file SHA-256. |
| C1-38 / 7 artifact SHA-256 does not name a semantic class | RETAINED | -01 LF 1151: "verifier MUST hash each signed artifact from its exact received" | Exact-byte identity is not an oracle. |
| C1-39 / 8 validate manifest/context/artifact file and digests | RETAINED | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | Corpus checks do not evaluate the CBAP-1 bytes. |
| C1-40 / 8 validate result invariants | CHANGED | -01 LF 2280: "7.2.1.  CBAP-1 structured-result transitions" | Re-derive B1-B22 closed transitions and 22 reasons from -01. |
| C1-41 / 8 positive filing_window_status not independently computed | RETAINED | -01 LF 1391: "filing_window_status is derived by step 22 of the CBAP-1 verification" | Manifest remains expected-result oracle; do not decode artifact. |
| C1-42 / 9 closed schemas reject unknown representation fields | RETAINED | -01 LF 1181: "The verifier-local inputs are abstract values, not a wire format;" | Transport syntax closed without imposing CBAP-1 validity. |
| C1-43 / 9 permissive invalid protocol inputs | CHANGED | -01 LF 1661: "2.   Before parsing or consuming any bundle byte, validate the" | Allow protocol-invalid typed inputs at schema layer, including every B2 category. |

## 3. Scope

This contract is not a replacement for the -01 draft.
It defines corpus representation, not a CBAP-1 verifier or generator.
