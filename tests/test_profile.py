import copy, json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_pages as B
import check_profile as P


class ProfileTest(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(P.read("registry/claims.json"))
        self.pages = {n: P.read(n) for n in P.PAGES}

    def broken(self, change):
        d = copy.deepcopy(self.d)
        change(d["claims"])
        return P.check_registry(d)

    def test_published_pages_pass(self):
        self.assertEqual(P.check_registry(self.d), [])
        self.assertEqual(P.check_pages(self.pages, self.d), [])

    def test_core_claims_are_present(self):
        ids = {c["claim_id"] for c in self.d["claims"]}
        self.assertLessEqual({"NAME-AGI", "RSI-CENSUS"} | {f"COL-{n}" for n in range(1, 9)}, ids)

    def test_pages_match_registry(self):
        self.assertEqual(self.pages["CLAIMS.md"], B.claims_page(self.d))
        self.assertEqual(self.pages["RESEARCH_INDEX.md"], B.index_page(self.d))
        self.assertEqual(self.pages["README.md"], B.readme(self.d, self.pages["README.md"]))
        wa = json.loads(P.read("registry/workflow_audit.json"))
        self.assertEqual(self.pages["VERIFICATION_STATUS.md"], B.verification_page(self.d, B.latest_recheck(), wa))

    def test_evidence_class_never_upgrades(self):
        outside = [e["person"] for e in self.d["status"]["external_checks"]]
        sup = next(c for c in self.d["claims"] if c["verdict"] == "SUPPORTED" and c["kind"] != "reproduction")
        self.assertEqual(B.evidence_class(sup, None, outside), "PARTIALLY SUPPORTED")
        self.assertEqual(B.evidence_class(sup, {"result": "FAIL"}, outside), "PARTIALLY SUPPORTED")
        self.assertEqual(B.evidence_class(sup, {"result": "TIMEOUT"}, outside), "PARTIALLY SUPPORTED")
        self.assertEqual(B.evidence_class(sup, {"result": "PASS"}, outside), "INTERNALLY REPRODUCED")
        self.assertEqual(B.evidence_class(dict(sup, kind="reproduction"), {"result": "PASS"}, outside), "INTERNALLY REPRODUCED")
        bad = dict(sup, verdict="NOT SUPPORTED", effect="-1.3 points [-2.4, -0.2]")
        self.assertEqual(B.evidence_class(bad, {"result": "PASS"}, outside), "REFUTED")
        self.assertEqual(B.evidence_class(dict(bad, effect="+0.04 [+0.02, +0.07]"), None, outside), "NOT ESTABLISHED")
        self.assertEqual(B.evidence_class(dict(bad, effect="-0.6 [-1.0, +0.1]"), None, outside), "NOT ESTABLISHED")
        self.assertEqual(B.evidence_class(dict(sup, verdict="PARTIALLY SUPPORTED"), {"result": "PASS"}, outside), "PARTIALLY SUPPORTED")

    def test_registry_faults_are_caught(self):
        sup = next(i for i, c in enumerate(self.d["claims"]) if c["verdict"] == "SUPPORTED")
        for change in (lambda c: c[sup].update(supporting_evidence=""), lambda c: c[sup].update(verdict="PROVEN"),
                       lambda c: c[sup].update(commit="main"), lambda c: c[sup].pop("falsifier"), lambda c: c.append(c[0])):
            self.assertTrue(self.broken(change))

    def test_page_faults_are_caught(self):
        for text in ("\nAGI is established.\n", "\nA breakthrough engine.\n", "\nIndependent external replications: 0\n",
                     "\n0 external attestations\n", "\n[x](missing.md)\n", "\n[x](#no-such-heading)\n"):
            pages = dict(self.pages, **{"RESEARCHERS.md": self.pages["RESEARCHERS.md"] + text})
            self.assertTrue(P.check_pages(pages, self.d), text)

    def test_hidden_outside_check_is_caught(self):
        pages = dict(self.pages, **{"README.md": self.pages["README.md"].replace("Darla Brown", "someone")})
        self.assertTrue(P.check_pages(pages, self.d))


if __name__ == "__main__":
    unittest.main()
