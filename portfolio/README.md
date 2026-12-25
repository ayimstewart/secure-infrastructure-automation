# Secure infrastructure automation — lab extension

**Status:** source study and offline tests only. This is not a deployed RHEL system or a STIG certification report.

Foundation: [Ansible Lockdown RHEL9-STIG](https://github.com/ansible-lockdown/RHEL9-STIG), upstream commit `d01963d8216a156078a9dbcec7220b60d9eb955a`. Its MIT licence and source remain in the separate upstream clone; see [UPSTREAM.md](../UPSTREAM.md). Read the upstream README first, especially Cautions, Requirements and Role Variables.

## Architecture
Windows workstation → WSL2 Ansible control node → isolated RHEL 9 VM → read-only checks → approved remediation in a snapshotted VM → repeat checks → comparison report.

## Understand the upstream
- `site.yml` invokes the full role and requires elevated privileges.
- `defaults/main/main.yml` holds options; `tasks/Cat1`, `Cat2`, `Cat3` are the control implementation.
- `meta/main.yml` declares minimum Ansible and required collections.
- Upstream remediation may be disruptive; its check mode is not supported as a safety guarantee.
- Start with a read-only baseline. Do not execute the full role on the Windows host, an employer network, or your daily-use Linux VM.

## Our additions
1. Read-only local audit for SELinux, firewalld and auditd.
2. Ansible inventory with authorisation disabled and a read-only playbook; no automated remediation added.
3. Strict before/after comparison, including regressions and unknowns.
4. Unit tests and GitLab CI job; the job performs no remote deployments.

From this directory, using Python 3.12 (PowerShell or Bash):
```sh
python -m unittest discover -s tests -v
python audit.py compare examples/before.synthetic.json examples/after.synthetic.json
```
Synthetic output is a test fixture, not a real compliance result. These three checks are not a complete STIG assessment.

## First supervised lab
- Install RHEL 9 on a disposable VM using official media; private VM network, VM console access and snapshot.
- Run `python3 audit.py collect > before.json` on the VM. Or install Ansible in WSL2, copy the example inventory, review the actual VM address and explicitly set `lab_authorized=true` only for the disposable VM, then run the read-only `audit.yml` play.
- Read the applicable upstream control in your separately cloned role and select a small change after review. Confirm a rollback snapshot before changing anything. Do not blindly run the complete role.
- Repeat the audit and compare the actual files. Keep timestamps, commands, rollback results and scan report. No credentials or employer data.
- Next phase: Terraform provisioning (choose a supported local hypervisor provider first), OpenSCAP, and a gated remediation pipeline. Not implemented yet.
