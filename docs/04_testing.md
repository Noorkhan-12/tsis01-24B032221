# Testing, security and quality

## Environment and traceability
Run `python tools/test_site.py` with Python Playwright and Chromium. Browser policy blocked direct local HTTP and file navigation; the harness inserts the actual HTML, CSS and JavaScript into an in-memory Chromium document. Language storage is simulated explicitly. Following the student-confirmed career and email update and footer/monogram fix, plus the academic-year correction, the rerun tests.csv contains 20 PASS results; every AC-01–AC-07 is mapped to at least one test. This is not a deployed-site or cross-browser test. See evidence/local-test-log.txt, desktop-en.png and mobile-en/kk/ru.png. External links were inspected for correct HTTPS destinations but not fetched. No form is implemented (not applicable).

## Defects and changes
- Iteration 1: 15 PASS, 2 FAIL, preserved in evidence/iteration-1-tests.csv. T-10 exposed missing direct anchors for subjects, plans and privacy; add navigation/footer links and rerun.
- T-11 initially failed because the test started from a previously focused interaction. Recheck on a fresh document; the skip link receives focus. This is a test-harness correction, not a confirmed site defect.
- Review also found an English-only decorative caption and an overly broad privacy claim. Translate the caption and explain possible hosting access logs. Extend T-01–03 to check localized heading and T-17 to inspect all languages.
- Final iteration and subsequent content revision: 17 PASS, 0 FAIL in the in-memory harness. The final CSV records the actual boolean assertions. The updated harness checks two professional experience cards in each language, the experience navigation anchor, the approved email address and GitHub link syntax. No human testing has happened yet.
- Student preview feedback: the footer Privacy link seemed inactive because the target was already near the bottom. Added a translated native dialog with Close and Escape, focus restoration and anchor fallback; removed the decorative 01 — 09 label. T-18 and T-19 pass; all 19 checks pass in the in-memory harness. See evidence/privacy-mobile.png.

- Student confirmed third-year status. Updated introduction and education cards in all three languages. T-20 verifies both locations in EN, KK and RU; final rerun: 20 PASS, 0 FAIL.

## Security and dependability
No login, credentials, server input, form, analytics, external dependencies or HTTP external resources. Text is inserted via textContent; language codes are allowlisted. Storage failure is handled. Git history and source snapshot provide a backup. Production HTTPS, link reachability and asset delivery are not verified until deployment.

## Outstanding manual / hosted checks (do not claim as executed)
Ask one other person to navigate and switch languages on their own device, record date, browser, task, result and feedback. Review Kazakh and Russian translations yourself. Test the published HTTPS URL in a desktop browser and a mobile browser, including all eight required sections and the professional experience section, three languages, link reachability, assets, real language preference reload, 375px overflow and screenshots. Add real test rows with evidence and update this report.
