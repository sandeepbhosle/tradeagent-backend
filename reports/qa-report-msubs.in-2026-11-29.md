# QA report: msubs.in (production), 29 November 2026

Method: gstack /qa (Full mode, browser surface), run with Playwright/Chromium in the cloud session.
staging.msubs.in could not be tested: it is behind Cloudflare Access. Sandeep chose production instead,
browsing and safe actions only (no sign-ups, payments, uploads or emails sent).

## Summary

**QA found 4 issues, fixed 3 (on `staging`, not yet on production), health score 98 → 100 (provisional: public pages only).**

| | |
|---|---|
| Pages tested | 9 public pages × desktop (1366 px) and phone (iPhone 13): home, login, register, contact, terms, privacy, refunds, delivery, a missing page |
| Flows tested | home navigation, scroll animations, FAQ, "Watch the tour" video, "ask us for a channel price" link, log-in errors, empty and invalid sign-up form |
| Not tested (blocked) | everything after sign-in: dashboard, upload, editor, live captions, billing, team. The test account has two-factor sign-in, so the session stops at the code screen |
| Console | 0 real errors. The only failures were Cloudflare's analytics script and a Google asset, which this sandbox's network blocks (not site bugs) |
| Links | 0 broken |
| Load time | 1.0–3.0 s per page (network idle), phone and desktop |
| Framework | Vue single-page app (Vite), nginx |

## Health score (provisional: public pages only)

| Category | Weight | Before | After (staging build, checked locally) |
|---|---|---|---|
| Console | 15% | 100 | 100 |
| Links | 10% | 100 | 100 |
| Visual | 10% | 100 | 100 |
| Functional | 20% | 97 | 100 |
| UX | 15% | 100 | 100 |
| Performance | 10% | 100 | 100 |
| Content | 5% | 89 | 97 |
| Accessibility | 15% | 97 | 100 |
| **Score** | | **98** | **100** |

## Issues

### ISSUE-001 · Medium · Content (search): no robots.txt or sitemap.xml
- **What:** https://msubs.in/robots.txt and /sitemap.xml returned the app's HTML page, so search engines get no sitemap and no guidance to keep the app (dashboard, jobs, admin, shared watch links, invoices) out of results.
- **Fix:** added `frontend/public/robots.txt` (public site allowed; app, shared links, invoices and API disallowed; points to the sitemap) and `frontend/public/sitemap.xml` (8 public pages). nginx serves files before the app fallback, so both will be served as files.
- **Status:** verified in the build (`dist/robots.txt`, `dist/sitemap.xml`); not yet on production. Commit `1767185` on `staging`.

### ISSUE-002 · Low · Accessibility: every page had the same browser title
- **What:** all pages were titled "mSUBS - AI subtitles, transcription & translation". Screen readers announce the title on each page change, and search results show it.
- **Fix:** each named page now gets its own title ("Log in · mSUBS", "Terms of Service · mSUBS", "Editor · mSUBS", …). The home page keeps the site title; the Watch page still sets its own.
- **Status:** verified in a browser against the built site. Commit `1767185` on `staging`.

### ISSUE-003 · Low · Functional (search): a missing page answers with status 200
- **What:** https://msubs.in/does-not-exist shows "Page not found" but the server returns 200, so search engines may index it.
- **Fix:** the "Page not found" screen now adds `noindex` (removed again on the next page). A true 404 status would need a server-side route list; not worth it now.
- **Status:** verified in a browser against the built site. Commit `1767185` on `staging`.

### ISSUE-004 · Low · Content: who mSUBS is for reads differently in different places
- **What:** the page description and footer say "for the media and music industry", while the home page sells to creators, studios and OTT, e-learning and business, and the Round 2 study recommends events, public meetings and broadcast too.
- **Status:** deferred. This is a positioning decision (Round 2 report, section 16), not a bug.

## What worked well
- Wrong password: clear message ("This email and password do not match our records."), no hint whether the account exists.
- Log-in and sign-up buttons stay disabled until the required fields are filled; the browser explains invalid email and short passwords; the show-password button has a label.
- No sideways scrolling on phones; no images without alt text; no unlabelled form fields.
- FAQ opens and closes; the tour video loads and plays (57 s).
- Pricing shows rupees with a dollar estimate and a per-hour equivalent on every plan, plus Live hours plans.

## To finish this QA
1. **Test account without two-factor sign-in** (or a staging Cloudflare Access service token) so the signed-in app can be tested: upload, editor, live captions, billing.
2. Merge `staging` to `main` after checking it on staging, then confirm https://msubs.in/robots.txt and /sitemap.xml return the files.
