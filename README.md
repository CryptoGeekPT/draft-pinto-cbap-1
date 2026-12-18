# CBAP-1 draft, inventory, contract, test vectors, structural validator

## Status

The current set is pinned to draft-pinto-cbap-1-01, published on
19 November 2026:
https://datatracker.ietf.org/doc/draft-pinto-cbap-1/01/

The normative authority is `authority/draft-pinto-cbap-1-01.txt`
(132287 bytes, SHA-256
`abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279`).
The -00 set remains unchanged as historical material. Its normative
authority is `authority/draft-pinto-cbap-1-00.txt` (107915 bytes).
Boundary numbers in the historical set follow -00. In -01, a new B2
covers verifier-local input validation, so -00 boundaries B2 through
B21 are B3 through B22 in -01.

Revision -02 was published on 5 December 2026:
https://datatracker.ietf.org/doc/draft-pinto-cbap-1/02/
Its text is `authority/draft-pinto-cbap-1-02.txt` (135154 bytes,
SHA-256
`618b36387e5814474d20427bd343b3c47513202a80769a7342c19d8b9030dfe7`).
The inventory, contract, schemas, structural validator and v1, v2
and v3 corpora remain pinned to -01. Revision -02 does not change
the expected result of any of the 220 v3 cases. The v1 and v2
manifests are byte-for-byte identical to their counterparts in v3.

## Current -01 set

- [Normative surface inventory](authority/CBAP-1-NORMATIVE-SURFACE-INVENTORY-PUBLIC-v1.1.md)
- [Corpus contract](contract/VECTOR-CORPUS-CONTRACT-01-PUBLIC-v1.0.md)
- [Validator invariants](contract/VALIDATOR-INVARIANTS-01-PUBLIC-v1.0.md)
- [Context representation](evidence/REPRESENTATION-CHOICES-01-PUBLIC-v1.0.md)
- [Manifest schema](contract/vector-manifest-01-v1.0.schema.json)
- [Context schema](contract/verification-context-01-v1.0.schema.json)
- [Test-key schema](contract/test-keys-01-v1.0.schema.json)
- [Structural validator](src/cbap1_validator_01_v1.py)
- [Schema tests](tests/test_schema_01_v1.py) and [cases](tests/schema-cases-01-v1.0.json)
- [Dependencies](requirements-01-v1.0.txt)

The -01 verifier-local inputs are abstract values. The JSON context
representation is a corpus convention, not a normative wire format.
The structural validator checks its pinned file digests at startup,
validates manifests and contexts against the schemas and invariants,
and checks the artifact and context digests in each manifest. It does
not verify CBAP-1 artifacts and is not a reference verifier or a
reference for verification results.

## Run the -01 validator and tests

The dependency file pins five packages. The tested Python version is
3.14.10. From the repository root, create a virtual environment outside
the repository and install the pinned dependencies (PowerShell):

```powershell
$validatorVenv = Read-Host 'Virtual environment path outside the repository'
python -B -m venv $validatorVenv
$validatorPython = Join-Path $validatorVenv 'Scripts/python.exe'
& $validatorPython -B -m pip --disable-pip-version-check --no-cache-dir install --no-compile -r requirements-01-v1.0.txt
```

Run validation on one manifest and run the schema tests:

```powershell
& $validatorPython -B src/cbap1_validator_01_v1.py vectors/cbap1-01-negative-v2/manifests/c2-39-unrelated-malformed-key.json
& $validatorPython -B tests/test_schema_01_v1.py
```

The v1, v2 and v3 corpora validate with this structural validator:
185 of 185 manifests in v1, 186 of 186 in v2, and 220 of 220 in v3.

## Historical -00 set

The -00 [inventory](authority/CBAP-1-NORMATIVE-SURFACE-INVENTORY-PUBLIC-v1.0-2026-09-16.md),
[contract](contract/VECTOR-CORPUS-CONTRACT-v0.1.md),
[invariants](contract/VALIDATOR-INVARIANTS-v0.1.md),
[validator](src/cbap1_validator.py), [tests](tests/test_validator.py),
[dependencies](requirements.txt) and -00 schemas remain in place.
They belong to the -00 authority, not the current -01 set.

## Licensing

The Internet-Drafts in `authority/draft-pinto-cbap-1-00.txt`,
`authority/draft-pinto-cbap-1-01.txt` and
`authority/draft-pinto-cbap-1-02.txt` are subject to the copyright and
licensing terms stated in those documents.

All other original material in this repository is licensed under the BSD
3-Clause License; see `LICENSE`.

## -01 corpora

The [CBAP-1 -01 negative test vectors](vectors/cbap1-01-negative-v1/) are available in the vectors directory.

The [v2 corpus](vectors/cbap1-01-negative-v2/) contains all 555 artifact, context and manifest files of v1 unchanged, with one additional vector. The [v1 directory](vectors/cbap1-01-negative-v1/) remains in place.

v1 and v2 use the -01 authority. v1 contains 182 negative vectors
and 3 positive controls; v2 contains 183 negative vectors and 3
positive controls. Their READMEs remain as published. Their statements
that the -01 inventory was not yet in the repository were true at the
time of publication.

The [v3 corpus](vectors/cbap1-01-negative-v3/) contains all 558
artifact, context and manifest files of v2 unchanged, and 34
additional cases (23 negative vectors and 11 positive controls).
The v1 and v2 directories remain in place.

The [P08 subconditions file](vectors/p08-subconditions-01-v1.0.json)
is informative. For each P08 signature case in the three -01 corpora,
it lists the first subcondition that fails in the order specified by
Section 5.2 of -01. The file is 2094 bytes and its SHA-256 is
`6841f564810e19e0f0aac2a8b1f5d26a82903c814bfdf26b23485afd363a4cc1`.
