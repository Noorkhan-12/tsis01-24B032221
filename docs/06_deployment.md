# Deployment and launch

Launch date: 6 December 2026. Platform: InfinityFree free hosting, free subdomain. Public URL: https://noorshirzad.infinityfree.me
Repository: https://github.com/Noorkhan-12/tsis01-24B032221 (public; student PowerShell output showed successful main branch push with nine development commits; current documentation update follows that push).

The student created the hosting account using GitHub sign-in, opened File Manager and uploaded index.html, style.css, content.js and app.js directly into htdocs. Their File Manager screenshot showed all four files. The student confirmed the website is live and all nine hosted checks passed. No login or test credentials are required. Four student-supplied screenshots show the three language views and a mobile emulator. See docs/evidence/live-test-confirmation.md and docs/tests.csv. The assistant did not independently open the hosted site successfully; the hosted results are student-reported.

## Release and submission
Final release tag: v1.0. Create this only after committing and pushing this documentation update. Use `git tag v1.0`, `git push origin v1.0` and `git rev-parse v1.0`. Submit the resulting full 40-character SHA in Microsoft Forms. The SHA is deliberately not embedded in the release commit itself, because changing its contents changes the SHA. The previously pushed website revision was 19479ef8d857ec175784efb6afd9637d4d2f34bc. Source code is unchanged in this documentation-only update.

## Limitations
- JavaScript required for complete multilingual content; no login or form by design.
- Local Chromium harness uses an in-memory source snapshot and simulated storage; no cross-browser audit.
- Live checks and independent review are student-reported; mobile screenshot is 440 px DevTools emulation, not a physical device capture; 375 px verified locally only.
- Teacher checkpoint approvals not supplied; independent AI-agent review and separate public ChatGPT project link not available.
