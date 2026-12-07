"""Regression tests for ARA Hooker alert/digest topic routing."""

from pathlib import Path
import re
import unittest
import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS_DIR = ROOT / ".github" / "workflows"
ACTIONS_DIR = ROOT / ".github" / "actions"

LEGACY_UNROUTED_PUBLISH_RE = re.compile(r"/publish/(ara-research|ai-research)(?:/|[\"'\s]|$)")

EXPECTED_VAR_WORKFLOWS = (
    "generative-research.yml",
    "daily-digest.yml",
    "ai-news-research.yml",
    "research-issue.yml",
    "daily-arxiv.yml",
    "hourly-twitter.yml",
    "liveness-check.yml",
    "production-synthetic.yml",
)

EXPECTED_ALERT_ACTIONS = (
    "deploy-health-alert",
    "lane-freshness-alert",
    "lane-content-alert",
    "production-surface-alert",
    "publication-health-alert",
)


class HookerAlertRoutingTest(unittest.TestCase):
    def test_no_workflow_or_action_hardcodes_legacy_unrouted_topics(self):
        offenders = []
        for path in sorted(WORKFLOWS_DIR.glob("*.yml")) + sorted(ACTIONS_DIR.glob("*/action.yml")):
            text = path.read_text(encoding="utf-8")
            if LEGACY_UNROUTED_PUBLISH_RE.search(text):
                offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(
            offenders,
            [],
            f"Hardcoded legacy Hooker publish topics remain in: {offenders}",
        )

    def test_ara_alert_workflows_use_configurable_hooker_ara_topic(self):
        for name in EXPECTED_VAR_WORKFLOWS:
            path = WORKFLOWS_DIR / name
            text = path.read_text(encoding="utf-8")
            with self.subTest(workflow=name):
                self.assertIn("vars.HOOKER_ARA_TOPIC", text)
                # Ensure valid YAML after edits.
                yaml.safe_load(text)

    def test_alert_composite_actions_default_topic_to_ara(self):
        for action_name in EXPECTED_ALERT_ACTIONS:
            path = ACTIONS_DIR / action_name / "action.yml"
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            with self.subTest(action=action_name):
                self.assertEqual(data["inputs"]["topic"]["default"], "ara")


if __name__ == "__main__":
    unittest.main()
