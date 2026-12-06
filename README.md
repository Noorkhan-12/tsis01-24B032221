# TSIS #01 — Personal portfolio
Noor Mohammad Shirzad | KBTU Information Systems | course metadata: 24B032221, Thu, 14 - 17 (verify group).

A responsive EN / KK / RU static portfolio featuring student-confirmed professional interpreting experience and approved email contact. No authentication, server-side data collection or dependencies. Local release candidate; production URL pending. Vibe-coding assistant: ChatGPT (GPT-6.2). No Bolt or other AI platform used for this portfolio.

## Run
Open src/index.html in a normal browser, or `python -m http.server 8000 --directory src` and visit the local development server. Deploy the four files in src directly to InfinityFree htdocs. For local tests: `pip install playwright`, `playwright install chromium`, then `python tools/test_site.py`. The included harness uses a real Chromium DOM with an inline source snapshot and simulated storage. It does not verify a deployed URL.

## Repository map
- src: website files; docs: requirements, design, test results, review, launch, reflection, checkpoints and evidence; ai: exchange records; submission: report, source, evidence, demo and presentation; tools: executable test harness.
- Acceptance: eight data-section markers; three data-testid language controls; translated metadata and html lang; no horizontal scrolling at 375px; all ACs traced to tests; no secrets or private documents.
- Follow AGENTS.md and LICENSES.md. Keep file names and CSV headers unchanged.

## Publish and submit
Create an EMPTY public GitHub repo named tsis01-24B032221 (no auto-generated README). If using the accompanying bundle, run `git clone tsis01-development.bundle tsis01-24B032221` then `cd tsis01-24B032221`, `git remote set-url origin https://github.com/Noorkhan-12/tsis01-24B032221.git`, `git branch -M main`, `git push -u origin main`. The account and repository URL are based on the student's previously supplied GitHub username; confirm before pushing. The zip also contains a source copy, but the bundle preserves multiple commits. Do not upload the bundle itself into the repository.

Complete outstanding human/hosted checks, review translations, record real AI exchanges and update all working files and matching PDFs. See docs/06_deployment.md. Fill submission.json with actual URLs (ChatGPT conversation link only if safe to share; do not expose personal chat history). Confirm the group. Commit updates, then tag v1.0, push the tag and get the full SHA. Submit the Microsoft Forms response by 2026-12-06 23:59 UTC+5.
