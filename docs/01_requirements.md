# Requirements baseline and Agile plan

## Audience, goals and scope
Prospective employers, university peers and collaborators should understand the student's education, professional experience, skills, achievements, projects and plans without needing an account. A public portfolio in English, Kazakh and Russian is the scope. No login, private photos, form submissions, analytics, database or paid hosting. Constraints: free InfinityFree HTTPS hosting, static assets in src, public GitHub repository, exact grading markers and UTF-8. Deadline: 6 December 2026.

## Risks
- Translation inaccuracies: review all three versions and use a single content dictionary.
- Privacy/copyright: publish only approved public information and self-authored design; no personal documents or unapproved contact details; the student-approved email is public.
- Deployment problems: use relative local paths and no build step; verify HTTPS and assets after upload.
- Accessibility/regression: keyboard access, visible focus, responsive widths and automated checks.
- Evidence integrity: retain real tests and AI conversations, never invent checkpoints.

## Prioritized backlog and two iterations
Iteration 1 (high priority): FR-01–FR-08, NFR-01–NFR-07, US-01–US-06; baseline, design, static prototype, local checks. Iteration 2: FR-09, NFR-08, US-07; translation review, robustness, responsive testing, security review and deployment readiness. See requirements.csv for IDs and acceptance criteria. A subsequent student-requested content revision adds professional experience and an approved email contact; the same tests were rerun. Actual checkpoint status is in 08_checkpoints.md; no teacher feedback has been supplied.
