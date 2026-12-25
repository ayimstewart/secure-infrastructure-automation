import subprocess
import unittest
from audit import collect, compare


class AuditTests(unittest.TestCase):
    def test_collect_only_explicit_pass(self):
        responses = iter([(0, "Enforcing"), (3, "inactive"), (1, "")])
        def run(args, **kwargs):
            rc, out = next(responses)
            return subprocess.CompletedProcess(args, rc, stdout=out)
        self.assertEqual(collect(run), {"selinux": "pass", "firewall": "fail", "auditd": "unknown"})

    def test_missing_program_unknown(self):
        def missing(*args, **kwargs):
            raise OSError("not installed")
        self.assertEqual(set(collect(missing).values()), {"unknown"})

    def test_delta(self):
        before = {"selinux": "fail", "firewall": "pass", "auditd": "unknown"}
        after = {"selinux": "pass", "firewall": "fail", "auditd": "pass"}
        result = compare(before, after)
        self.assertEqual(result["improved"], ["selinux"])
        self.assertEqual(result["regressed"], ["firewall"])
        self.assertEqual(result["unknown"], ["auditd"])

    def test_missing_or_bad_status_rejected(self):
        with self.assertRaises(ValueError):
            compare({}, {})
        with self.assertRaises(ValueError):
            compare(dict.fromkeys(("selinux","firewall","auditd"), []),
                    dict.fromkeys(("selinux","firewall","auditd"), "pass"))
