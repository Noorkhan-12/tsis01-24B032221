# TSIS #01 — Personal portfolio
Noor Mohammad Shirzad | KBTU Information Systems | course metadata: 24B032221, Thu, 14 - 17 (verify group).

A responsive EN / KK / RU static portfolio featuring student-confirmed professional interpreting experience and approved email contact. No authentication, server-side data collection or dependencies. Live site: https://noorshirzad.infinityfree.me. Public repository: https://github.com/Noorkhan-12/tsis01-24B032221. Vibe-coding assistant: ChatGPT (GPT-6.2). No Bolt or other AI platform used for this portfolio.

## Run
Open src/index.html in a normal browser, or `python -m http.server 8000 --directory src` and visit the local development server. Deploy the four files in src directly to InfinityFree htdocs. For local tests: `pip install playwright`, `playwright install chromium`, then `python tools/test_site.py`. The included harness uses a real Chromium DOM with an inline source snapshot and simulated storage. It does not verify a deployed URL.

## Repository map
- src: website files; docs: requirements, design, test results, review, launch, reflection, checkpoints and evidence; ai: exchange records; submission: report, source, evidence, demo and presentation; tools: executable test harness.
- Acceptance: eight data-section markers; three data-testid language controls; translated metadata and html lang; no horizontal scrolling at 375px; all ACs traced to tests; no secrets or private documents.
- Follow AGENTS.md and LICENSES.md. Keep file names and CSV headers unchanged.

## Release and submit
The student uploaded the four src files to InfinityFree and pushed the nine development commits to the public repository. Twenty local checks passed; nine hosted checks and positive independent review were confirmed by the student. See docs/06_deployment.md and docs/evidence/live-test-confirmation.md for limitations and screenshots. The AI evidence records actual exchanges; teacher approvals and a separate public ChatGPT project link were not supplied. Verify group and review all claims before submission. Commit and push the final documentation, then tag v1.0 and obtain the full SHA using `git rev-parse v1.0`. Submit Microsoft Forms by 2026-12-06 23:59 UTC+5.
