# Security Policy

## Reporting a Vulnerability, Sensitive Incident, or Secret Exposure

Do **not** open a public GitHub issue (including bug, blocker, handoff, or progress forms) for security vulnerabilities, sensitive incident details, suspected credential leaks, or access-control concerns.

Instead:
1. Use GitHub's private vulnerability reporting via **Security → Advisories → Report a vulnerability**:
   `https://github.com/aasim2001/SM-EquityAI/security/advisories/new`
2. If private advisories are unavailable, notify the repository owner directly through an out-of-band private channel and pause affected work until resolved.

## Required Security Practices

- **No committed secrets:** Never commit `.env` files, API keys, broker tokens, database passwords, certificates, or private keys.
- **Local-only synthetic configuration:** Commit only `.env.example` templates with clearly marked local/synthetic placeholder values.
- **No live broker execution:** Local development, tests, and CI workflows operate strictly in **paper mode** with synthetic fixtures. Live trading, real broker orders, and production deployment credentials are prohibited.
- **Minimal CI permissions:** GitHub Actions workflows must declare least-privilege read-only permissions (`permissions: contents: read`) and pin third-party actions by full commit SHA.
