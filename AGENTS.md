# Repository instructions
- Scope: static personal portfolio in EN, KK and RU. No auth, analytics or private visitor data.
- Run locally: `python -m http.server 8000 --directory src`; open http://localhost:8000 for local development only.
- Run checks: `python tools/test_site.py` (Python Playwright and Chromium required). Production must be HTTPS.
- Keep content in src/content.js; use textContent rather than injecting HTML. Use semantic elements, relative paths, UTF-8, stable data-testid and data-section values.
- Acceptance: all AC IDs in docs/requirements.csv map to tests; at 375px no horizontal overflow; every language updates title and html lang; no broken essential links or missing assets; record real results only.
- Never commit secrets, credentials, private photos or personal contact data. Keep all submission paths and CSV headers unchanged.
