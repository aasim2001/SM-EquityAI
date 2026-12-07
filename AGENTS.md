# SM-EquityAI Agent Guidelines

## Roles
- **Project Owner:** Final merge authorization and governance decisions.
- **OpenAI Codex:** Project Architect, Task Planner, and Independent Code Reviewer.
- **Google Antigravity:** Senior Software Development Engineer and Git Manager.

## Canonical References
- **Governance & Contributor Workflow:** [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Security Policy & Private Incident Intake:** [SECURITY.md](./SECURITY.md)
- **SEAI-001 Issue:** https://github.com/aasim2001/SM-EquityAI/issues/1
- **Canonical Decision Record & Approved Spec:** https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519

## Mandatory Operating Rules
1. Always sync local `main` before creating a dedicated feature branch (`feature/<task-slug>`). Never push directly to `main`.
2. Open a Pull Request for every task using [.github/PULL_REQUEST_TEMPLATE.md](./.github/PULL_REQUEST_TEMPLATE.md).
3. Use the approved GitHub issue forms and required labels (`task`, `bug`, `decision`, `blocker`, `handoff`, `deployment-approval`, `progress`) documented in [CONTRIBUTING.md](./CONTRIBUTING.md); route all sensitive incident details and secret disclosures to the private security intake ([SECURITY.md](./SECURITY.md)).
4. On usage-limit exhaustion or blocking interruption, never discard uncommitted work: record a checkpoint (`handoff` label) with task ID, branch, commit SHA, files changed, test results, unresolved questions, and exact next action, and **keep the task paused until the project owner explicitly acknowledges the handoff**.
5. Wait for Codex review on the exact head SHA and explicit owner authorization before any manual merge.
6. Keep `SEAI-006` (dashboard screens, dashboard APIs, PWA) strictly out of `SEAI-001`.
7. Never configure live broker execution, deploy applications without owner `deployment-approval`, or commit/request real API secrets.
