# Build journal

## 2026-12-24 — initial AI-assisted study branch

- Cloning the upstream sources initially failed certificate verification in the preparation environment. Retried with the environment-provided trusted proxy CA, without turning off TLS verification.
- Pinned the RHEL9-STIG source revision and reviewed the upstream role and licence.
- Added the read-only audit, comparison, fixtures, explicit lab-authorisation guard, and CI test scaffold.
- Four unit tests passed with synthetic data. No RHEL VM assessment or remediation was performed.

## 2026-12-25 — portfolio publication

- Prepared an independent extension repository instead of republishing the entire upstream project.
- Reran the Python unit tests and fixture example; results are in [TEST-RESULTS.md](TEST-RESULTS.md).
- Next: conduct the same tests and deployment on the owner's Windows laptop, document actual observations, and record measured results.
