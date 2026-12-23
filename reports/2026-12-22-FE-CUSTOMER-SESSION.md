# 02-003 — Customer session provider and Guest/DEV UX

Status DONE. DEV-visible Vercel/Render browser UAT, responsive acceptance and final deployment checks passed. Product visual design remains the implemented DEV foundation, not a completed booking product design.

## Implemented scope
- Feature-owned contracts/store/provider/panel, integrated existing home and tabs. No new page or production login. Header follows Guest/active DEV state; shared button preserves expanded accessibility state.
- In-memory bearer only; public snapshot has validated identity/expiry, never token/password. Login verifies REST identity before active; no arbitrary customer ID, local JWT trust, refresh or persistent token storage.
- Expiry timer and per-request checks, immediate local logout/abort/cache clear, server revoke attempt, resume REST revalidation, cold restart Guest, late-response epochs and private cache bypass. Missing configuration keeps Guest functional. Offline logout clears local access but cannot promise server revocation before short expiry.
- Optional EXPO_PUBLIC_ENABLE_DEV_SESSION visibility defaults false and contains no secret; backend Development+Enabled remains the security gate. SSR runtime and build flag must agree. Form secret clears on submit/collapse. Vercel flag not changed; only Guest is intended live.

## Actual verification
-15 new tests PASS: decoders, Guest access denial, missing config, REST identity validation, mismatched identity, auth/default-off/rate errors, login/logout and stale-response races, duplicate login suppression, exact expiry, cache isolation, restart/resume/network loss, real loopback HTTP transport against a test double.
- Existing26 API +3 design +7 SSR tests PASS:51 FE tests total. Lint/typecheck clean. Web export and final Android/iOS Hermes exports PASS under .expo/session-final. Export is not APK/IPA installation or device UAT.
- Local browser reused page5, no new tabs: Guest and DEV form, expand/collapse, disabled empty submission, password masking and keyboard Tab to submit verified; no console errors after serving static assets correctly. Initial SSR-only harness caused bundle404; corrected local harness without source workaround.
- Requested resize320/768/1024/1440 returned actual1920; not valid responsive evidence. Screenshot and subsequent emulate call stalled, waits terminated. New responsive/screenshot acceptance remains pending. Temporary local SSR server stopped after checks.
- Git diff/check and12 staged file scope reviewed; no source secrets or generated outputs committed. Source dependencies/lock unchanged, only npm script added.

## Audit finding and release limit
npm audit --omit=dev --audit-level=high exited1:14 advisory nodes,12 high/2 moderate. Existing plist3.1.1 chain simple-plist -> xcode -> Expo config-plugins and minimatch build/fingerprint tooling; no parser/upload/glob-input feature added. Targeted exported JS identifier search found no bplist/simple-plist/node_modules/plist/globparts references, a limited assessment. No claim audit is clean. Automatic force fix proposes Expo52 downgrade and was not run. Track SDK-compatible remediation under11-001 before production/native release, review29/12/2026. Sources: [plist](https://github.com/advisories/GHSA-rwwr-mcmf-whxp), [minimatch](https://github.com/advisories/GHSA-g3hv-75wg-m249).

## Pending acceptance
Vercel deployment DHehmR7PWJPqJPEny4SUV8WSQTs1 initially pending for e5567c7; verify Ready/status and public Guest-only HTTP behavior.02-002 requires operator import into the existing Render dialog; positive login/identity/re-login/logout via actual DEV service remains unverified. Enable FE DEV visibility only when that service is ready, then browser integration and responsive regression. No task marked DONE from mocks or code alone.

Implementation and current SDK references: FE docs/SESSION.md; [SDK58](https://docs.expo.dev/versions/v58.0.0/), [React store/SSR](https://react.dev/reference/react/useSyncExternalStore), [RN0.88 AppState](https://reactnative.dev/docs/0.88/appstate).

## Final deployed checkpoint
Vercel dashboard confirms Ready/Current deployment DHehmR7PWJPqJPEny4SUV8WSQTs1, Production label tracking source dev/e5567c7193b8e4774a3e49d16c07efe3d19fcb82, canonical alias ymo-fe-user.vercel.app. GitHub Vercel check is success for that exact SHA.10 public HTTP checks PASS (root/services/query/404,5 script assets and session-module presence), recorded in [smoke JSON](2026-12-22-FE-CUSTOMER-SESSION-smoke.json). Browser public Guest text and default-hidden DEV form verified; console has no errors/warnings. No Vercel env changes or new tabs. FE remote/local dev match and source tree clean.

Initial public smoke failures were false negatives: PowerShell piped non-ASCII Vietnamese literals without explicit UTF8 OutputEncoding. Correcting the verifier encoding resolved the mismatch. Dashboard/DOM and correct UTF8 HTTP now agree; no application regression or CDN fix required. Windows/Linux bundle hashes differ, so validation relies on source SHA/dashboard and live module/assets rather than equating hashes across platforms. Earlier speculation about stale root HTML is superseded.

Final fresh BE fetch still3d6252a.02-002 remains blocked on existing Render config import (not owner permission); positive login/logout/identity not claimed.02-003 also BLOCKED for that dependency and responsive/new screenshot acceptance.9/47 DONE,0 IN_PROGRESS,2 BLOCKED,36 TODO. No source changes after passing final build/test checks, no claim of native-device UAT or clean dependency audit.

## Render dependency resolved
Owner settings deployed Live dep-dcl3qqvlk1mc73f415pg at3d6252a.02-002 DONE after16 enabled runtime checks. Actual FE store/transport e5567c7 -> Render passed7 checks (Guest, real grant activation/identity, private REST, resume, logout and subsequent Guest denial); all test sessions logged out. [Evidence](2026-12-22-FE-CUSTOMER-SESSION-real-api.json). Runtime import blocker superseded.02-003 is IN_PROGRESS for enabling intended DEV-visible UI and completing browser/responsive checks; no browser/native positive-login claim.

## DEV-visible rollout and real browser UAT started
Production-label Vercel environment explicitly reverified as Branch Tracking dev with alias ymo-fe-user.vercel.app. Added only Config EXPO_PUBLIC_ENABLE_DEV_SESSION=true; no API origin/secret changes. Vercel required Verify Your Identity for redeploy; owner completed directly, then deployment4JWhagzEab2DwuR27rk3fjkrDj4J reached Ready for e5567c7. No Git push or alternate deployment bypassed the challenge.

A fresh headless Chrome process uses Playwright1.66.1 installed separately in workspace .tools/browser-checks; no user profile, visible user tab, app dependency/lock change, trace/HAR/video or secret output. Real UAT has reached actual300-second expiry wait after valid/invalid login, identity-driven active UI, route persistence, logout and cold-reload Guest checks; full result still pending at this checkpoint.

Local DEV-visible responsive proof now supersedes earlier native-tool limitations:320/390/768/1024/1440 actual widths, no horizontal overflow, both input heights48px; light/dark screenshots visually inspected. Evidence: [measurements](2026-12-22-session-responsive/results.json), [mobile form](2026-12-22-session-browser/form-light-320.png), [desktop form](2026-12-22-session-browser/form-light-1440.png), [dark form](2026-12-22-session-browser/form-dark-1440.png). No credentials or backend mutations in this local layout check.

Owner asked whether the current interface is draft/final. Clarified it is the implemented DEV foundation, not a completed product design: brand/navigation/components work, map/search/booking UX belongs to later phases, and the DEV test form is technical tooling, not production customer login. No claim of owner approval for final product appearance.

## Completed browser UAT — final source deployment pending
25 real browser checks PASS on app source e5567c7 with deployed Vercel flag enabled (4JWhagzEab2DwuR27rk3fjkrDj4J), using actual Render3d6252a. Covers invalid401/valid200, identity-driven UI/header, route navigation preserving memory session, logout204, cold reload Guest, actual300-second expiry without clock override, offline logout and online recovery.5 exact viewport widths and light/dark screenshots passed. Browser page errors0, unexpected console errors0; expected bad-credential401 console error1. All successfully issued verification sessions were revoked by logout/re-login or expired; final successful logout confirmed.

Evidence [browser results](2026-12-22-session-browser/browser-results.json), [active UI](2026-12-22-session-browser/active-desktop.png), [expired UI](2026-12-22-session-browser/expired-desktop.png), with8 sanitized screenshots. No trace/HAR/video, user-profile access or credential/token output. Headless browser closed. These are Chromium Web checks, not Android/iOS installation/device UAT.

Committed repeatable opt-in tests/session-browser.cjs and updated FE docs/SESSION.md in b38d474b022efc86f4b6049f3a0c980bab2478fc, pushed dev after fresh fetch still e5567c7. Exactly2 files changed; no application src/api/app.json/vercel.json/package/lock delta from the actual app source just tested. Lint/typecheck/diff check PASS. Final Vercel deployment check for metadata commit still required before task DONE.

## DONE — final source and deployment verified
FE dev b38d474b022efc86f4b6049f3a0c980bab2478fc matches origin/dev, clean. Vercel A9gHZeJ573FBAEtVxoykL9WKFChp Ready/Current, source dev/b38d474; GitHub Vercel check success. Final10 public HTTP checks PASS: root/services/query/404,5 script assets and exact-origin Render preflight. [Final deployment evidence](2026-12-22-session-final-deploy.json). App src/api/app.json/vercel.json/package/lock byte-for-byte unchanged from e5567c7 used by the25-check actual browser UAT. Repeating the five-minute UAT for docs/test-only commit was unnecessary; final deployment/module checks verify release continuity.

Acceptance met: Guest public boundary, real DEV session UI, identity-driven header, memory-only token, expiry/logout/reload behavior, private cache/request isolation, keyboard/form errors and5 responsive widths with light/dark visual evidence. Existing51 local checks,16 BE enabled checks and7 actual store-to-Render checks remain valid. Real browser expiry waited300s; no mocks or clock override. All browser test sessions expired/revoked, no credential/token/logging artifacts. Native device installation/OS lifecycle UAT remains Phase11, inherited14 Expo-toolchain advisory nodes remain tracked for SDK-compatible remediation, review29Dec; no clean-audit or production-auth claim.

02-003 DONE;11/47 DONE,0 IN_PROGRESS,0 BLOCKED,36 TODO, Phase02 3/4. Next02-004 SuperApp adapter/stub and integration test doubles; no actual host dependency required for that stub. Prior pending/blocker checkpoints in this report are historical and superseded by this final result.
