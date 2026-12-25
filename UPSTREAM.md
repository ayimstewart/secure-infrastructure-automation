# Upstream sources

- Repository: [ansible-lockdown/RHEL9-STIG](https://github.com/ansible-lockdown/RHEL9-STIG)
- Source revision: [d01963d8216a156078a9dbcec7220b60d9eb955a](https://github.com/ansible-lockdown/RHEL9-STIG/tree/d01963d8216a156078a9dbcec7220b60d9eb955a)
- Licence: MIT — MindPoint Group / Ansible Lockdown; the original repository retains the original copyright and permission notice.
- Our additions: read-only audit, comparison logic, fixtures, Ansible audit playbook and CI test job. This repository does not redistribute the full upstream role.

For study, retain the independent upstream clone and check out the pinned revision. Read its README, `site.yml`, `defaults/main/main.yml` and `tasks/` before making any changes to a disposable RHEL VM. Upstream documentation warns the remediation role can be disruptive. Do not apply it to production.
