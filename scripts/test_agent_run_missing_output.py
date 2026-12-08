"""agent-run must fail an empty agent run with the agent's own reason.

AI News Research run 47928660723: the Claude step ended `success` (5 turns,
$0.25) without writing a file, and the job died in "Commit expected-path
changes" on `fatal: pathspec 'research/2026-12-07-ai-news.md' did not match
any files` — a git error that said nothing about why the agent stopped.
These tests run the two real steps from the action in a throwaway repo.
"""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ACTION = ROOT / ".github/actions/agent-run/action.yml"
EXPECTED = "research/2026-12-07-ai-news.md\nresearch/summaries/2026-12-07-summary.txt\n"


def step(name):
    steps = yaml.safe_load(ACTION.read_text())["runs"]["steps"]
    matches = [s for s in steps if s.get("name") == name]
    assert len(matches) == 1, name
    return matches[0]


class MissingOutputTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name) / "repo"
        self.repo.mkdir()
        self.env = {
            "PATH": os.environ["PATH"], "HOME": self._tmp.name, "RUNNER_TEMP": self._tmp.name,
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
            "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
        }
        (self.repo / "scripts").mkdir()
        for name in ("classify_claude_execution.py", "summarize_claude_execution.py"):
            (self.repo / "scripts" / name).write_text((ROOT / "scripts" / name).read_text())
        (self.repo / "research/summaries").mkdir(parents=True)
        (self.repo / "research/summaries/.gitkeep").write_text("")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.pre = self.git("rev-parse", "HEAD").strip()

    def tearDown(self):
        self._tmp.cleanup()

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.repo, env=self.env, check=True,
                              capture_output=True, text=True).stdout

    def run_step(self, name, **extra):
        env = dict(self.env, EXPECTED_PATHS=EXPECTED, ALLOWED_PATHS=EXPECTED,
                   LABEL="AI news research", PRE_SHA=self.pre, **extra)
        return subprocess.run(["bash", "-c", step(name)["run"]], cwd=self.repo, env=env,
                              capture_output=True, text=True)

    def transcript(self, **result):
        base = {"type": "result", "is_error": False, "num_turns": 5,
                "total_cost_usd": 0.25, "result": "done"}
        base.update(result)
        path = Path(self._tmp.name) / "execution.json"
        path.write_text(json.dumps([{"type": "system"}, base], indent=2))
        return str(path)

    def test_commit_step_survives_an_agent_that_wrote_nothing(self):
        proc = self.run_step("Commit expected-path changes")
        self.assertEqual(0, proc.returncode, proc.stderr)
        self.assertNotIn("pathspec", proc.stderr)
        self.assertEqual(self.pre, self.git("rev-parse", "HEAD").strip())

    def test_commit_step_commits_the_one_file_that_exists(self):
        (self.repo / "research/2026-12-07-ai-news.md").write_text("# news\n")
        proc = self.run_step("Commit expected-path changes")
        self.assertEqual(0, proc.returncode, proc.stderr)
        self.assertEqual("research/2026-12-07-ai-news.md\n",
                         self.git("diff", "--name-only", f"{self.pre}..HEAD"))

    def test_explain_step_reports_the_agents_own_reason(self):
        exec_file = self.transcript(
            result="Bash is unavailable in this sandbox,\nso I could not search.",
            permission_denials=[{"tool_name": "Bash", "tool_input": {"command": "curl x"}}])
        proc = self.run_step("Explain missing agent output", EXEC_FILE=exec_file,
                             EFFECTIVE_BACKEND="claude", EFFECTIVE_ADAPTER="agent-run")
        self.assertEqual(0, proc.returncode, proc.stderr)
        lines = proc.stdout.splitlines()
        self.assertEqual(1, len(lines), proc.stdout)
        line = lines[0]
        self.assertTrue(line.startswith("::error title=AI news research wrote no output::"))
        for needle in ("research/2026-12-07-ai-news.md", "backend claude",
                       "agent ended success (5 turn(s), $0.2500)", "denied tool calls: Bash x1",
                       "Bash is unavailable in this sandbox, so I could not search."):
            self.assertIn(needle, line)
        self.assertNotIn("curl x", line)

    def test_explain_step_cannot_be_used_to_inject_workflow_commands(self):
        exec_file = self.transcript(result="ok\n::set-output name=x::y %0A::error::z")
        proc = self.run_step("Explain missing agent output", EXEC_FILE=exec_file,
                             EFFECTIVE_BACKEND="claude", EFFECTIVE_ADAPTER="agent-run")
        lines = proc.stdout.splitlines()
        self.assertEqual(1, len(lines), proc.stdout)
        self.assertEqual(1, lines[0].count("::error"))
        self.assertNotIn("::set-output", lines[0])
        self.assertNotIn("%0A", lines[0])

    def test_explain_step_is_silent_when_every_expected_path_was_committed(self):
        (self.repo / "research/2026-12-07-ai-news.md").write_text("# news\n")
        (self.repo / "research/summaries/2026-12-07-summary.txt").write_text("s\n")
        self.assertEqual(0, self.run_step("Commit expected-path changes").returncode)
        proc = self.run_step("Explain missing agent output", EXEC_FILE=self.transcript(),
                             EFFECTIVE_BACKEND="claude", EFFECTIVE_ADAPTER="agent-run")
        self.assertEqual((0, ""), (proc.returncode, proc.stdout))

    def test_explain_step_points_isolated_adapters_at_their_own_notice(self):
        proc = self.run_step("Explain missing agent output", EXEC_FILE="",
                             EFFECTIVE_BACKEND="cursor-grok-4p6-fast", EFFECTIVE_ADAPTER="cursor")
        self.assertIn("isolated cursor adapter", proc.stdout)

    def test_explain_step_runs_before_the_guard_and_never_fails_the_run(self):
        names = [s.get("name") for s in yaml.safe_load(ACTION.read_text())["runs"]["steps"]]
        self.assertLess(names.index("Commit expected-path changes"),
                        names.index("Explain missing agent output"))
        self.assertLess(names.index("Explain missing agent output"),
                        names.index("Require committed output"))
        self.assertNotIn("exit 1", step("Explain missing agent output")["run"])


if __name__ == "__main__":
    unittest.main()
