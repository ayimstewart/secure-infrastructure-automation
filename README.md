# Automated Secure Infrastructure Lab

A DevSecOps learning project focused on Red Hat Enterprise Linux (RHEL), Ansible, system hardening, security evidence, and CI/CD validation. Designed for a disposable lab VM on a Windows workstation.

**Status:** initial offline tests passed. A live RHEL deployment, formal STIG assessment, Terraform provisioning, and a hosted CI/CD run are planned, not completed.

## Architecture

```mermaid
flowchart LR
    W[Windows workstation / WSL2] --> A[Ansible control node]
    A --> R[Isolated RHEL 9 VM]
    R --> B[Read-only baseline checks]
    B --> M[Reviewed hardening / snapshot rollback]
    M --> P[Post-change checks]
    P --> C[Python comparison and regression report]
    T[Synthetic fixtures] --> CI[GitLab CI test job]
    CI --> C
```

## Implemented

- Read-only checks for SELinux, firewalld and auditd with explicit pass, fail and unknown results.
- Before/after JSON comparison that reports improvements, regressions and unknown checks.
- Ansible playbook with an explicit lab-authorisation guard and RHEL 9 validation.
- Four Python unit tests and a GitLab CI test configuration. No remote remediation is performed by CI.

## Run the offline tests

Install Python 3.12, clone the repository, then run:

```powershell
cd portfolio
python -m unittest discover -s tests -v
python audit.py compare examples/before.synthetic.json examples/after.synthetic.json
```

The fixtures are deliberately synthetic. A sample improvement from 1/3 to 3/3 checks is not a measured STIG compliance result.

See [Portfolio lab guide](portfolio/README.md), [Build journal](docs/BUILD-JOURNAL.md), and [Upstream sources](UPSTREAM.md).

## Roadmap

- [x] Offline security check and regression comparison
- [x] Lab inventory and read-only automation scaffold
- [x] Unit tests and CI job configuration
- [ ] Disposable RHEL 9 VM deployment and evidence capture
- [ ] Reviewed Ansible hardening and rollback exercises
- [ ] OpenSCAP reports and remediation validation
- [ ] Terraform provisioning for a supported local hypervisor
- [ ] Hosted CI run and measured provisioning performance

## Attribution

Portfolio owner: [Stewart Ayim](https://github.com/ayimstewart). Initial extensions were AI-assisted; learning and live verification remain ongoing. This project studies and integrates Ansible Lockdown's MIT-licensed RHEL9-STIG role; it is not the original role or a claim of formal DoD compliance.
