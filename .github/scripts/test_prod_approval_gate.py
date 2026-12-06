import importlib.util, unittest, os
spec = importlib.util.spec_from_file_location("gate", os.path.join(os.path.dirname(__file__), "prod-approval-gate.py"))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)

def pr(author="qchay", sha="abc", base="main", merged=True):
    return {"number": 9, "user": {"login": author}, "base": {"ref": base},
            "merge_commit_sha": sha, "merged_at": "2026-12-06T00:00:00Z" if merged else None}
def rv(user, state, t): return {"user": {"login": user}, "state": state, "submitted_at": t}

class Gate(unittest.TestCase):
    def test_all_others_approved(self):
        ok, r, m, a = g.evaluate(pr(), [rv("bobbyfeeno","APPROVED","1"), rv("swervehtx","APPROVED","2")])
        self.assertTrue(ok); self.assertEqual(m, [])
    def test_author_not_required_and_self_approval_irrelevant(self):
        ok, *_ = g.evaluate(pr("bobbyfeeno"), [rv("qchay","APPROVED","1"), rv("swervehtx","APPROVED","2")])
        self.assertTrue(ok)
    def test_zero_approvals(self):
        ok, r, m, a = g.evaluate(pr(), [])
        self.assertFalse(ok); self.assertEqual(sorted(m), ["bobbyfeeno","swervehtx"])
    def test_one_missing(self):
        ok, r, m, a = g.evaluate(pr(), [rv("bobbyfeeno","APPROVED","1")])
        self.assertFalse(ok); self.assertEqual(m, ["swervehtx"])
    def test_comment_only_does_not_count(self):
        ok, r, m, a = g.evaluate(pr(), [rv("bobbyfeeno","COMMENTED","1"), rv("swervehtx","APPROVED","2")])
        self.assertFalse(ok); self.assertEqual(m, ["bobbyfeeno"])
    def test_comment_after_approval_keeps_approval(self):
        ok, *_ = g.evaluate(pr(), [rv("bobbyfeeno","APPROVED","1"), rv("bobbyfeeno","COMMENTED","3"), rv("swervehtx","APPROVED","2")])
        self.assertTrue(ok)
    def test_changes_requested_after_approval_blocks(self):
        ok, r, m, a = g.evaluate(pr(), [rv("bobbyfeeno","APPROVED","1"), rv("bobbyfeeno","CHANGES_REQUESTED","3"), rv("swervehtx","APPROVED","2")])
        self.assertFalse(ok); self.assertEqual(m, ["bobbyfeeno"])
    def test_re_approval_after_changes_requested_passes(self):
        ok, *_ = g.evaluate(pr(), [rv("bobbyfeeno","CHANGES_REQUESTED","1"), rv("bobbyfeeno","APPROVED","4"), rv("swervehtx","APPROVED","2")])
        self.assertTrue(ok)
    def test_dismissed_approval_does_not_count(self):
        ok, r, m, a = g.evaluate(pr(), [rv("bobbyfeeno","DISMISSED","1"), rv("swervehtx","APPROVED","2")])
        self.assertFalse(ok); self.assertEqual(m, ["bobbyfeeno"])
    def test_case_insensitive_logins(self):
        ok, *_ = g.evaluate(pr("QChay"), [rv("BobbyFeeno","APPROVED","1"), rv("SwerveHTX","APPROVED","2")])
        self.assertTrue(ok)
    def test_no_pr(self):
        ok, r, m, a = g.evaluate(None, [])
        self.assertFalse(ok); self.assertEqual(r, "no_pr")
    def test_find_pr_requires_exact_merge_commit_and_base(self):
        self.assertIsNotNone(g.find_merged_pr([pr(sha="abc")], "abc", "main"))
        self.assertIsNone(g.find_merged_pr([pr(sha="zzz")], "abc", "main"))      # commit inside PR, not the merge result
        self.assertIsNone(g.find_merged_pr([pr(base="dev")], "abc", "main"))     # merged into another branch
        self.assertIsNone(g.find_merged_pr([pr(merged=False)], "abc", "main"))   # open/closed unmerged
    def test_alert_text_plain(self):
        t = g.alert_text("missing_approvals", ["swervehtx"], 9, "")
        self.assertIn("live site was NOT updated", t); self.assertIn("swervehtx", t)

if __name__ == "__main__":
    unittest.main(verbosity=2)
