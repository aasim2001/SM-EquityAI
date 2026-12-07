"""Verify read-only GitHub Actions workflow permissions, SHA pinning, and secret hygiene."""

import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS_DIR = REPO_ROOT / ".github" / "workflows"


def check_workflows() -> None:
    """Validate all workflow YAML files are read-only, SHA-pinned, and secret-free."""
    workflows = sorted(WORKFLOWS_DIR.glob("*.yml")) + sorted(WORKFLOWS_DIR.glob("*.yaml"))
    if not workflows:
        raise SystemExit("No GitHub Actions workflow files found.")

    for wf in workflows:
        text = wf.read_text(encoding="utf-8")
        if re.search(r"(?m)^\s*contents:\s*write\b", text) or "write-all" in text:
            raise SystemExit(f"Disallowed write permission in {wf}")
        if not re.search(r"(?m)^permissions:\s*\n\s+contents:\s*read\b", text):
            raise SystemExit(f"Missing top-level 'permissions: contents: read' in {wf}")
        if re.search(r"\$\{\{\s*secrets\.", text):
            raise SystemExit(f"Disallowed secret reference in {wf}")
        if re.search(r"(?m)^\s*(?:-\s*)?environment:", text):
            raise SystemExit(f"Disallowed deployment environment in {wf}")

        uses_matches = re.findall(r"(?m)^\s*(?:-\s*)?uses:\s*([^\s#]+)", text)
        if not uses_matches:
            raise SystemExit(f"Expected SHA-pinned actions in {wf}, found none.")
        for ref in uses_matches:
            if not re.fullmatch(r"[^@]+@[0-9a-f]{40}", ref):
                raise SystemExit(f"Action is not pinned by 40-char commit SHA in {wf}: {ref}")


def check_tracked_env_files() -> None:
    """Ensure no real .env files are tracked in git (only .env.example allowed)."""
    result = subprocess.run(
        ["git", "ls-files"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    for path in result.stdout.splitlines():
        name = Path(path).name
        if (name == ".env" or name.startswith(".env.")) and name != ".env.example":
            raise SystemExit(f"Disallowed environment file tracked in git: {path}")


def check_compose_loopback_ports() -> None:
    """Ensure Compose published ports bind strictly to 127.0.0.1."""
    compose_file = REPO_ROOT / "docker-compose.yml"
    text = compose_file.read_text(encoding="utf-8")
    port_lines = re.findall(r'(?m)^\s*-\s*["\']?([^"\'\n]+:\d+)["\']?\s*$', text)
    if not port_lines:
        raise SystemExit("Expected published ports in docker-compose.yml, found none.")
    for mapping in port_lines:
        if not mapping.startswith("127.0.0.1:"):
            raise SystemExit(f"Compose port mapping must bind to 127.0.0.1: {mapping}")


def main() -> int:
    """Run all governance and secret-hygiene checks."""
    check_workflows()
    check_tracked_env_files()
    check_compose_loopback_ports()
    print("Governance, workflow permission, SHA-pinning, loopback, and secret checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
