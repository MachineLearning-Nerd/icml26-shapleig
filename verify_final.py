"""Fail-closed verification for the published ShaplEIG repository surface."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CANONICAL = "MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>"
REQUIRED_FILES = (
    "README.md",
    "STATUS.md",
    "CLAIM_EVIDENCE.md",
    "SOURCE_MANIFEST.md",
    "BRANCH_AUDIT.md",
    "CITATION.cff",
    "repro/src/validate_release_candidate.py",
    ".trackio/logbook/pages/current-verification/page.md",
)
EXPECTED_VERDICTS = (
    (".openresearch/artifacts/claim_1/result.json", "verdict", "VERIFIED"),
    (".openresearch/artifacts/claim_2/result.json", "claim_2_verdict", "BLOCKED"),
    (".openresearch/artifacts/claim_2/result.json", "claim_3_verdict", "BLOCKED"),
    (".openresearch/artifacts/claim_3/result.json", "verdict", "FALSIFIED"),
    (".openresearch/artifacts/claim_4/result.json", "verdict", "FALSIFIED"),
    (".openresearch/artifacts/claim_5/result.json", "verdict", "BLOCKED"),
)


def command(*args: str) -> str:
    completed = subprocess.run(
        args,
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    return completed.stdout


def main() -> None:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit(f"missing required files: {missing}")

    current_branch = command("git", "branch", "--show-current").strip()
    if current_branch != "main":
        raise SystemExit(f"expected current branch main, got {current_branch!r}")

    remote = command("git", "remote", "get-url", "origin").strip()
    if remote.rstrip("/").removesuffix(".git") != (
        "https://github.com/MachineLearning-Nerd/icml26-shapleig"
    ):
        raise SystemExit(f"unexpected origin: {remote}")

    refs = command("git", "for-each-ref", "--format=%(refname)").splitlines()
    forbidden = [ref for ref in refs if "/orx/" in ref or ref.endswith("/master")]
    if forbidden:
        raise SystemExit(f"legacy branches remain: {forbidden}")

    identity_lines = command(
        "git", "log", "--all", "--format=%an <%ae>%x09%cn <%ce>"
    ).splitlines()
    noncanonical = [
        line for line in identity_lines if line.split("\t") != [CANONICAL, CANONICAL]
    ]
    if noncanonical:
        raise SystemExit(f"non-canonical commit identities: {noncanonical[:3]}")

    for relative, key, expected in EXPECTED_VERDICTS:
        data = json.loads((ROOT / relative).read_text())
        if data.get(key) != expected:
            raise SystemExit(f"{relative}: expected {key}={expected!r}")

    command(sys.executable, "repro/src/validate_release_candidate.py")
    pytest_output = command(sys.executable, "-m", "pytest", "-q", "repro/tests")
    if "passed" not in pytest_output:
        raise SystemExit("focused pytest run did not report passing tests")

    print("FINAL_VERIFICATION_PASS")
    print(f"branch={current_branch}")
    print(f"origin={remote}")
    print("commit_identity=canonical")
    print("claim_verdicts=C1 VERIFIED; C2 BLOCKED; C3 FALSIFIED; C4 FALSIFIED; C5 BLOCKED")
    print("release_gate=PASS")
    print("focused_tests=PASS")


if __name__ == "__main__":
    main()
