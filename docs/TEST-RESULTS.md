# Test results — 2026-12-25

Executed with Python 3.12.16 in a preparation environment. Not a live infrastructure deployment.

~~~text
test_collect_only_explicit_pass (test_audit.AuditTests.test_collect_only_explicit_pass) ... ok
test_delta (test_audit.AuditTests.test_delta) ... ok
test_missing_or_bad_status_rejected (test_audit.AuditTests.test_missing_or_bad_status_rejected) ... ok
test_missing_program_unknown (test_audit.AuditTests.test_missing_program_unknown) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
{
  "before_pass": 1,
  "after_pass": 3,
  "improved": [
    "auditd",
    "selinux"
  ],
  "regressed": [],
  "unknown": []
}
The comparison is based on synthetic fixtures.
~~~
