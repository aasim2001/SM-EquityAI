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
5. **No automatic merges or deployments:** Merges are manual only. No deployment workflows are permitted.
6. **Scope discipline:** Responsive dashboard screens, dashboard APIs, and PWA implementation are reserved for `SEAI-006`.
7. **Safety & secrets:** No live trading, no real broker execution, and no real credentials or `.env` files in commits or CI.

### Manual Merge Checklist

Before manually merging any Pull Request into `main`, verify every item:

- [ ] PR originates from a dedicated feature branch (not `main`).
- [ ] PR description links the governing issue and canonical decision record (`https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519`), base SHA, and current head SHA.
- [ ] All required CI checks pass on the exact current head commit SHA.
- [ ] Acceptance evidence (tests, migrations, readiness `200`/`503`, Compose smoke) matches the exact current head SHA.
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

### Local Full-Stack Smoke (Docker Compose)
```bash
cp .env.example .env
docker compose config
docker compose up --build -d --wait
```
