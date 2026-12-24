"""Run with: python3 -m unittest discover tests"""
import copy
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".claude/skills/rmit-compliance"
sys.path[:0] = [str(SKILL / "scripts"), str(ROOT / "tools")]
import collect_evidence  # noqa: E402
import lookup  # noqa: E402
import render_report  # noqa: E402

FIXTURES = ROOT / "evals/fixtures"
PARAS = lookup.load()


class Validate(unittest.TestCase):
    def test_skill_is_consistent(self):
        r = subprocess.run([sys.executable, str(ROOT / "tools/validate.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_eval_paragraphs_exist(self):
        for case in json.loads((ROOT / "evals/evals.json").read_text())["cases"]:
            for item in case["must_find"]:
                self.assertEqual(len(lookup.find(item["para"], PARAS)), 1, item["para"])


class Lookup(unittest.TestCase):
    def test_forms(self):
        for query, want in {"10.54": "10.54", "10.54(d)(e)": "10.54", "§10.54": "10.54", "App 5 E.1(c)": "App 5 E.1",
                            "app5 e.1": "App 5 E.1", "Appendix 3 7": "App 3 7", "App 2 Cash 1": "App 2 Cash 1",
                            "App 12 5.1.2": "App 12 5.1.2"}.items():
            self.assertEqual(lookup.find(query, PARAS), [want], query)

    def test_ranges_and_groups(self):
        self.assertEqual(lookup.find("10.53-10.57", PARAS), ["10.53", "10.54", "10.55", "10.56", "10.57"])
        self.assertEqual(lookup.find("App 9", PARAS), ["App 9 1", "App 9 2"])
        self.assertEqual(lookup.find("10.99", PARAS), [])
        self.assertEqual(lookup.find("hello", PARAS), [])

    def test_text_is_unscrambled(self):
        self.assertIn("- (b) the adoption of robust and secure processes in managing cryptographic key lifecycles", PARAS["10.20"]["text"])
        self.assertIn("- (c) the financial institution must be prepared to suspend", PARAS["App 9 2"]["text"])

    def test_levels(self):
        for pid, want in {"10.54": "S", "10.51": "G", "App 5 E.1": "S*", "App 10 B.1": "G*", "App 9 2": "M*"}.items():
            self.assertEqual(lookup.level(PARAS[pid]), want)


class Evidence(unittest.TestCase):
    def test_finds_planted_risks(self):
        found = collect_evidence.collect(FIXTURES / "loan-api")
        for name in ("TLS verification turned off", "Weak hash or cipher", "Non-cryptographic random near a secret",
                     "Possible hard-coded secret", "Possible Malaysian ID number (NRIC)", "Possible payment card number",
                     "Personal data or secrets in logs", "Open CORS policy", "SMS OTP or server-made OTP", "AI or LLM use"):
            self.assertIn(name, found["signals"])
        self.assertEqual([(v["tool"], v["version"], v["eol"]) for v in found["versions"]], [("python", "3.8", "2024-10-07")])
        self.assertIn("sms.vendor-gateway.test", found["external_hosts"])

    def test_never_prints_protected_values(self):
        found = collect_evidence.collect(FIXTURES / "loan-api")
        for text in (json.dumps(found), collect_evidence.to_markdown(found, 8)):
            for value in ("fixture-not-a-real-key-0001", "900101-14-0000", "4111 1111"):
                self.assertNotIn(value, text)

    def test_mask(self):
        for line, secret in (('password = "two words here"', "words"), ("api_key: abc123def", "abc123def"),
                             ("https://bob:hunter2@db.test", "hunter2"), ("Authorization: Bearer abc.def", "abc.def"),
                             ('log("AKIAABCDEFGHIJKLMNOP")', "AKIAABCD"), ("ic 900101-14-0000", "0000")):
            self.assertNotIn(secret, collect_evidence.mask(line))

    def test_clean_repo_has_no_risks(self):
        found = collect_evidence.collect(FIXTURES / "ops-tool")
        self.assertEqual([k for k, v in found["signals"].items() if v["kind"] == "risk"], [])
        for name in ("Maker-checker", "Audit log", "Security scanning", "Encryption at rest", "Retention setting"):
            self.assertIn(name, found["signals"])

    def test_diff_mode_sees_only_changed_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)

            def git(*args):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                                "-C", tmp, *args], check=True, capture_output=True)
            git("init", "-q", "-b", "main")
            (repo / "a.py").write_text("old = get(url, verify=False)\n")
            git("add", ".")
            git("commit", "-qm", "base")
            git("checkout", "-qb", "work")
            (repo / "a.py").write_text("old = get(url, verify=False)\nh = hashlib.md5(x)\n")
            git("commit", "-qam", "change")
            (repo / "new.py").write_text("DEBUG = True\n")
            found = collect_evidence.collect(repo, "main")
            self.assertEqual(found["changed_files"], ["a.py", "new.py"])
            self.assertEqual(sorted(found["signals"]), ["Debug mode on", "Weak hash or cipher"])
            self.assertEqual(found["signals"]["Weak hash or cipher"]["hits"][0]["at"], "a.py:2")
            with self.assertRaises(SystemExit):
                collect_evidence.collect(repo, "no-such-branch")

    def test_works_without_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.py").write_text("x = get(u, verify=False)\n")
            self.assertIn("TLS verification turned off", collect_evidence.collect(Path(tmp))["signals"])


class Report(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL / "assets/findings.example.json").read_text(encoding="utf-8"))

    def problems(self, **change):
        data = copy.deepcopy(self.data)
        data["findings"][0].update(change)
        return "\n".join(render_report.check(data, PARAS))

    def test_example_is_valid(self):
        self.assertEqual(render_report.check(self.data, PARAS), [])
        text = render_report.render(self.data)
        self.assertIn("| ❌ Gap | 1 |", text)
        self.assertIn("To be confirmed", text)

    def test_rejects_bad_findings(self):
        self.assertIn("unknown paragraph", self.problems(para="10.99"))
        self.assertIn("needs evidence", self.problems(evidence=[]))
        self.assertIn("needs a severity", self.problems(severity=None))
        self.assertIn("only S and S*", self.problems(para="App 9 2(c)", severity="high"))
        self.assertIn("can only be low", self.problems(para="10.51"))
        self.assertIn("status must be", self.problems(status="ok"))

    def test_csv_blocks_formulas(self):
        self.data["findings"][0]["recommendation"] = "=1+1"
        self.assertEqual(render_report.check(self.data, PARAS), [])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "f.csv"
            render_report.write_csv(self.data, path)
            with open(path, encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0]["Recommendation"], "'=1+1")


if __name__ == "__main__":
    unittest.main()
