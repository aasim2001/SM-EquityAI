# Contributing to SM-EquityAI

## Governance & Canonical Records

- **Project Repository:** `aasim2001/SM-EquityAI`
- **Bootstrap Base `main` SHA:** `9e4828e55b872203489a2402db7d680d27c1f876`
- **SEAI-001 Approval Issue:** https://github.com/aasim2001/SM-EquityAI/issues/1
- **Canonical Decision Record & Approved Foundation Specification:** https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519

### Procedural Repository Safeguards (`SEAI-001` Decision)

On 7 December 2026, the project owner reviewed GitHub branch protection settings and recorded that branch protection rules are **unenforced** for this private repository under the current plan.

**Residual risk:** GitHub may technically allow a direct push to `main` or a merge without required checks, independent review, or owner authorization. Safeguards depend on all participants following the manual process below. **If any bypass occurs, pause work immediately and notify the owner on [Issue #1](https://github.com/aasim2001/SM-EquityAI/issues/1) before resuming.**

### Mandatory Development Rules

1. **Dedicated feature branches only:** Never commit or push directly to `main` after initial bootstrap.
2. **Pull Request required:** Every change must be submitted via a Pull Request targeting `main`.
3. **Exact-SHA review:** Codex (Project Architect & Reviewer) reviews the exact PR diff and test evidence on the current head commit SHA.
4. **Explicit owner authorization:** The project owner must explicitly authorize merging the exact reviewed head SHA. Any new commit pushed to the PR branch invalidates prior review and authorization.
5. **No automatic merges or deployments:** Merges are manual only. No deployment workflows are permitted without explicit owner approval via the `deployment-approval` intake.
6. **Scope discipline:** Responsive dashboard screens, dashboard APIs, and PWA implementation are reserved for `SEAI-006`.
7. **Safety & secrets:** No live trading, no real broker execution, and no real credentials or `.env` files in commits or CI.

### Approved GitHub Communication Workflow & Required Labels

Blank public issues are disabled (`.github/ISSUE_TEMPLATE/config.yml`). All project communication uses structured GitHub Issue Forms with required labels, PR comments, or the private security intake channel:

| Workflow Purpose | Issue Form / Channel | Required Label | Notes |
| --- | --- | --- | --- |
| Task Specifications | `task_spec.yml` | `task` | Scope, exclusions, acceptance criteria |
| Bug Reports | `bug_report.yml` | `bug` | Reproducible non-sensitive defects |
| Decisions & Governance | `decision_record.yml` | `decision` | Architecture, procedural safeguards, scope rulings |
| Blockers, Missing Credentials & Test Failures | `blocker_or_test_failure.yml` | `blocker` | Never paste real secrets or tokens |
| Agent Handoffs & Usage-Limit Checkpoints | `agent_handoff.yml` | `handoff` | Required hold/resume checkpoint record |
| Deployment Approvals | `deployment_approval.yml` | `deployment-approval` | Mandatory owner gate prior to any deployment |
| Progress Reports | `progress_report.yml` | `progress` | Milestone updates and verification summaries |
| Security Vulnerabilities & Sensitive Incidents | [Private Advisory Intake](https://github.com/aasim2001/SM-EquityAI/security/advisories/new) | _(private)_ | Keep all sensitive incident details & secret leaks out of public issues (see [SECURITY.md](./SECURITY.md)) |

### Usage-Limit Pause, Checkpoint & Resume (Hold) Procedure

If an agent approaches usage-limit exhaustion or encounters a blocking interruption:

1. **Preserve all work:** Never discard uncommitted changes. Save work cleanly on the active `feature/<task-slug>` branch (never on `main`).
2. **File a handoff checkpoint:** Open or update an **Agent Handoff** issue (`agent_handoff.yml`, label `handoff`) recording:
   - Task ID
   - Feature branch and exact commit SHA
   - Files changed and uncommitted-work preservation status
   - Exact test/CI results
   - Unresolved questions or blockers
   - Exact next action
3. **Mandatory hold:** The interrupted task **must stay paused** once the checkpoint is written.
4. **Authorized resume:** Do not resume work until the **project owner explicitly acknowledges the handoff** and authorizes continuation.

### Manual Merge Checklist

Before manually merging any Pull Request into `main`, verify every item:

- [ ] PR originates from a dedicated feature branch (not `main`).
- [ ] PR description links the governing issue and canonical decision record (`https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519`), base SHA, and current head SHA.
- [ ] All required CI checks pass on the exact current head commit SHA.
- [ ] Acceptance evidence (tests, migrations, `/healthz` `200`, `/readyz` `200`/`503`, `127.0.0.1` Compose bindings, Compose smoke) matches the exact current head SHA.
- [ ] Codex has issued an explicit review approval on the exact current head SHA.
- [ ] Project owner has explicitly authorized merging the exact current head SHA.

## Pinned Local Toolchain

- **Python:** `3.12` (`.python-version`) managed with `uv`
- **Node.js:** `24 LTS` (`.nvmrc`) with `npm`
- **Database:** `PostgreSQL 16` (via Docker Compose)
- **Containers:** Docker & Docker Compose v2

## Local Verification Commands

### API (`apps/api`)
```bash
cd apps/api
uv sync --locked
uv run ruff check .
uv run pytest
```

### Web (`apps/web`)
```bash
cd apps/web
npm ci
npm run lint
npm run typecheck
npm run build
```

### Local Full-Stack Smoke (Docker Compose, Loopback-Bound to `127.0.0.1`)
```bash
cp .env.example .env
docker compose config -q
docker compose up --build -d --wait
```
