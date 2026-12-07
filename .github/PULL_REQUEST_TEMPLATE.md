## References
- **Task / Issue:** #<issue-number> (e.g., `Refs #1`)
- **Canonical Decision Record & Approved Spec:** https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519
- **Base `main` SHA:** `9e4828e55b872203489a2402db7d680d27c1f876`
- **Reviewed Head Commit SHA:** `<exact-head-sha>`

## Summary of Changes
- Describe the implemented changes concisely.

## Explicit Scope & Safety Boundaries
- [ ] Changes stay strictly within the approved task specification.
- [ ] Dashboard screens, dashboard APIs, and PWA features remain reserved for `SEAI-006`.
- [ ] No live trading, real broker execution, or production deployment workflows included.
- [ ] No secrets, credentials, or non-placeholder `.env` files committed.

## Acceptance & Verification Evidence
Record exact command outputs, exit codes, and CI run links for the **current head SHA**:
- [ ] Clean locked installs (`uv sync --locked`, `npm ci`)
- [ ] Python lint (`ruff check`) and tests (`pytest`)
- [ ] Alembic migration repeatability (`alembic upgrade head` repeated / clean cycle)
- [ ] API liveness (`GET /healthz` -> `200`), readiness (`GET /readyz` -> `200` when DB/schema compatible; `503` when unavailable or incompatible)
- [ ] TypeScript lint, typecheck, and production build (`npm run lint`, `npm run typecheck`, `npm run build`)
- [ ] Docker Compose validation (`docker compose config --format json` confirming `127.0.0.1` bindings, `docker compose up --build -d --wait`)
- [ ] Web paper-mode startup smoke route (`200`) and post-restart PostgreSQL volume persistence
- [ ] GitHub Actions workflow permissions (`contents: read` only) and secret checks verified

## Rollback Instructions
1. Do not force-push `main`.
2. Before merge: close this PR or revert commits on the feature branch.
3. After merge: run `git revert -m 1 <merge-commit-sha>` via a new PR targeting `main`, and restore any schema change with `alembic downgrade <target-revision>` if applicable.

## Manual Merge Checklist (Procedural Safeguards)
Because GitHub branch protection rules are not enforced on this private repository under the current plan (see [decision record](https://github.com/aasim2001/SM-EquityAI/issues/1#issuecomment-7488424519)), all merges must satisfy every check manually:
- [ ] Work performed on a dedicated feature branch (never pushed directly to `main`).
- [ ] All PR CI checks pass on the exact head commit SHA.
- [ ] Codex has independently reviewed the exact PR diff and test evidence for this head SHA and issued an approval verdict.
- [ ] Project owner has explicitly authorized merging **this exact reviewed head SHA** (any subsequent commit invalidates prior review and authorization).
- [ ] Merge is performed manually by an authorized maintainer; no automatic merges or deployments.

## Handoff
- **Current status:** Ready for Codex review / Awaiting owner authorization
- **Exact next action:** Codex reviews `<exact-head-sha>` and test evidence.
