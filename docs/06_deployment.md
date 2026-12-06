# Deployment and launch

Status: local release candidate only. No InfinityFree account, website URL, production deployment, launch date or public GitHub commit verified in this session. Do not claim launch.

1. Review public content and translations. Create a free InfinityFree account and free subdomain. Do not buy a domain or plan.
2. In File Manager, open the site's htdocs directory and upload the contents of src (index.html, style.css, content.js, app.js), not the src folder itself. Remove only the default placeholder page if necessary.
3. Open the actual HTTPS site in desktop and mobile browsers; check all languages, links, assets, language preference and layout. Record screenshots under docs/evidence/ and the actual URL, date and limitations here.
4. Create public GitHub repository tsis01-24B032221. Push the included development history using the Git bundle (see README). Do not upload private credentials. Update submission.json, README and submission text files with actual URLs. Record launch and manual checks, complete AI evidence, regenerate PDFs/presentation.
5. Commit all evidence and final files before tagging. Run `git tag v1.0`, `git push origin v1.0`, `git rev-parse v1.0`. Copy the full 40-character SHA into Microsoft Forms. Only the submitted SHA is graded.

Hosting limitations: not yet observed; static-only site, no login or form by design. Public HTTPS and external link checks pending. Launch screenshots pending. Source archive and Git history exist locally.
