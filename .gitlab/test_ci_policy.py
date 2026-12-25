from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


class GitLabPolicyTest(unittest.TestCase):
    def check_required_job(self, job):
        self.assertRegex(job["image"], r"@sha256:[0-9a-f]{64}$")
        self.assertIs(job.get("allow_failure", False), False)
        self.assertEqual(job.get("when", "on_success"), "on_success")
        for key in ("rules", "only", "except", "extends", "services"):
            self.assertNotIn(key, job)

    def test_pipeline_keeps_both_jobs_blocking(self):
        pipeline = yaml.safe_load((ROOT / ".gitlab-ci.yml").read_text())
        self.assertEqual(
            pipeline["include"],
            [{"local": "templates/bun-test.yml", "inputs": {"working_directory": "fixture"}}],
        )
        self.assertNotIn("bun-test", pipeline)
        self.assertNotIn("default", pipeline)
        self.assertNotIn("allow_failure", pipeline)

        with (ROOT / "templates/bun-test.yml").open() as template:
            _, jobs = yaml.safe_load_all(template)
        self.check_required_job(jobs["bun-test"])
        self.check_required_job(pipeline["ci-policy"])

    def test_required_job_rejects_policy_violations(self):
        pinned_job = {"image": f"bun@sha256:{'a' * 64}"}
        for violation in (
            {"image": "bun:latest"},
            {"allow_failure": True},
            {"allow_failure": {"exit_codes": [1]}},
            {"when": "manual"},
            {"rules": [{"when": "never"}]},
        ):
            with self.subTest(violation=violation), self.assertRaises(AssertionError):
                self.check_required_job(pinned_job | violation)


if __name__ == "__main__":
    unittest.main()
