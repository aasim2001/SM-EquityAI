# SM-EquityAI Agent Guidelines

## Roles
- **Project Owner:** Final merge authorization and governance decisions.
- **OpenAI Codex:** Project Architect, Task Planner, and Independent Code Reviewer.
- **Google Antigravity:** Senior Software Development Engineer and Git Manager.

## Canonical References
- **Governance & Contributor Workflow:** [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Security Policy:** [SECURITY.md](./SECURITY.md)
- **SEAI-001 Issue:** https://github.com/aasim2001/SM-EquityAI/issues/1
- **Canonical Decision Record & Approved Spec:** https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519

## Mandatory Operating Rules
1. Always sync local `main` before creating a dedicated feature branch (`feature/<task-slug>`). Never push directly to `main`.
2. Open a Pull Request for every task using [.github/PULL_REQUEST_TEMPLATE.md](./.github/PULL_REQUEST_TEMPLATE.md).
3. Record exact head commit SHA, verification outputs, workflow/secret checks, and rollback notes on the PR.
4. Wait for Codex review on the exact head SHA and explicit owner authorization before any manual merge.
5. Keep `SEAI-006` (dashboard screens, dashboard APIs, PWA) strictly out of `SEAI-001`.
6. Never configure live broker execution, deploy applications, or commit/request real API secrets.
