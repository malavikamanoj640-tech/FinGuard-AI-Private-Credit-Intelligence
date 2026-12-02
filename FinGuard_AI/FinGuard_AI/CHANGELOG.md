# Changelog

## GitHub readiness and security upgrade

- Added Flask-WTF CSRF protection to POST forms and the local AI JSON endpoint.
- Changed sign-out to a CSRF-protected POST action.
- Replaced the hard-coded development secret with a generated local-only secret and explicit production secret enforcement.
- Added configurable session-cookie settings, session lifetime and login session renewal.
- Added standard security response headers.
- Added PDF/PNG/JPEG file-signature checks in addition to extension validation and retained the 8 MB request limit.
- Hardened private document download path resolution and improved cleanup on upload/database failures.
- Made demo-account creation configurable and disabled it in production mode.
- Added `.env` loading, an expanded `.env.example`, updated setup instructions and public-repository hygiene guidance.
- Added automated security regression tests and a GitHub Actions Python check workflow.
- Preserved the existing Flask/MySQL modules, bundled ML model, synthetic dataset, Qwen/Ollama integration, templates and Midnight Plum & Champagne styling.
