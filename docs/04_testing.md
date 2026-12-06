# Testing, security and quality

## Environment and traceability
Run `python tools/test_site.py` with Python Playwright and Chromium. Browser policy blocked direct local HTTP and file navigation; the harness inserts the actual HTML, CSS and JavaScript into an in-memory Chromium document. Language storage is simulated explicitly. Following the student-confirmed career and email update and footer/monogram fix, plus the academic-year correction, the rerun tests.csv contains 20 PASS results; every AC-01–AC-07 is mapped to at least one test. This is not a deployed-site or cross-browser test. See evidence/local-test-log.txt, desktop-en.png and mobile-en/kk/ru.png. External links were inspected for correct HTTPS destinations but not fetched. No form is implemented (not applicable).

## Defects and changes
- Iteration 1: 15 PASS, 2 FAIL, preserved in evidence/iteration-1-tests.csv. T-10 exposed missing direct anchors for subjects, plans and privacy; add navigation/footer links and rerun.
- T-11 initially failed because the test started from a previously focused interaction. Recheck on a fresh document; the skip link receives focus. This is a test-harness correction, not a confirmed site defect.
- Review also found an English-only decorative caption and an overly broad privacy claim. Translate the caption and explain possible hosting access logs. Extend T-01–03 to check localized heading and T-17 to inspect all languages.
- Final iteration and subsequent content revision: 17 PASS, 0 FAIL in the in-memory harness. The final CSV records the actual boolean assertions. The updated harness checks two professional experience cards in each language, the experience navigation anchor, the approved email address and GitHub link syntax. Human review was subsequently reported at launch (see below).
- Student preview feedback: the footer Privacy link seemed inactive because the target was already near the bottom. Added a translated native dialog with Close and Escape, focus restoration and anchor fallback; removed the decorative 01 — 09 label. T-18 and T-19 pass; all 19 checks pass in the in-memory harness. See evidence/privacy-mobile.png.

- Student confirmed third-year status. Updated introduction and education cards in all three languages. T-20 verifies both locations in EN, KK and RU; final rerun: 20 PASS, 0 FAIL.

## Security and dependability
No login, credentials, server input, form, analytics, external dependencies or HTTP external resources. Text is inserted via textContent; language codes are allowlisted. Storage failure is handled. Git history and source snapshot provide a backup. Production HTTPS and link reachability were subsequently confirmed by the student; no independent hosted security audit was conducted.

## Hosted checks and independent review
On 6 December 2026, the student confirmed all nine live checks passed (T-21–T-29): HTTPS, English, Kazakh, Russian, navigation, privacy, email/GitHub links, mobile layout and Back to Top. This gives 20 local automated checks and 9 student-reported hosted checks, not 29 automated tests. Four screenshots show three desktop languages and a 440 × 956 mobile emulator view. The screenshot set does not show the browser address bar or the hosted privacy dialog. See evidence/live-test-confirmation.md and the live-*.png files. The student confirmed their friend reviewed the website, liked it and found no problem. Reviewer identity, device and individual steps were not provided. No changes were required based on that feedback.

## Remaining verification limits
No full linguistic review, independent automated production test, cross-browser test, physical-phone screenshot or live 375 px screenshot is available. The 375 px overflow test passed locally. Form validation is not applicable. Student confirmations are distinct from assistant-executed checks.
