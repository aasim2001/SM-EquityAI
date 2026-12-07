# SM-EquityAI

Foundation repository for **SM-EquityAI** (paper-mode scaffold).

## Governance & Process
- **Contributor & Merge Safeguards:** [CONTRIBUTING.md](./CONTRIBUTING.md)
- **Agent Guidelines:** [AGENTS.md](./AGENTS.md)
- **Security Policy:** [SECURITY.md](./SECURITY.md)
- **SEAI-001 Approval & Spec:** https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519

## Repository Layout
- `apps/api` — FastAPI service (Python 3.12, `uv`), SQLAlchemy 2, Alembic baseline, `/health/live`, and `/health/ready`
- `apps/web` — Next.js App Router service (Node.js 24 LTS, `npm`), minimal paper-mode startup smoke route
- `docker-compose.yml` — Pinned local stack (`postgres` 16, `migrate`, `api`, `web`)
- `.env.example` — Safe local-only placeholder configuration
- `.github/` — Issue forms, PR template, and read-only PR CI workflow

> Note: Responsive dashboard screens, dashboard APIs, and PWA implementation are reserved for `SEAI-006`.
