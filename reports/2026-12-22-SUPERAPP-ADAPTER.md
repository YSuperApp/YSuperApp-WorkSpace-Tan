# 02-004 — SuperApp adapter/stub

Status DONE after scoped commit and exact-source deployment verification below. No real SuperApp host is required for this task. D-012 host issuer/transport/exchange/revocation agreement and11-004 production readiness stay open; no production host login is enabled.

## Implemented boundary
- Added src/integrations/superapp/session-adapter.ts: unavailable default, bounded/cancellable acquire returning an internal YMo lease and per-connection revoke subscription. Internal lease is not a host wire payload and chooses no raw bridge/OAuth/native protocol.
- Reused clean core session-store and existing CustomerBearer identity REST validation. Matching issuer+subject is required before active, backend denial leaves Guest; tokens stay in memory. Host logout calls lease-owned revoke instead of the DEV logout endpoint. Grant/revoke/logout races, stale callbacks, timeout and invalid leases fail closed; revocation survives REST resume and clears/aborts state before bounded server release.
- UI/provider/routes/assets/package and dirty docs/SESSION/browser tests from the other window remain untouched. New handoff docs/SUPERAPP-ADAPTER.md is separate. No BE source/config/migration edit or new endpoint/provider/key.

## Latest BE merge and reuse
BE Tan/dev4a06966 includes Quyen PR#5/H3/Redis dispatch and is Render Live dep-dcl4gfou01pc73eqlpbg. Existing Customer auth/ownership is reused. [Inventory and coordination gaps](2026-12-22-BE-MERGE-REUSE.md): reuse presence/recipient/locks/routing/realtime later; reconcile persisted DriverSessionId contrary D-017/D-022, missing Car4/Car7 SeatCount input, status mapping and authoritative quote/fare before User booking. No duplicate Trip/dispatch implementation or migration applied.

## Verification
-15 new host boundary tests +15 existing session +26 API +3 design =59 PASS;7 published-snapshot SSR checks PASS (66 total). Typecheck/lint clean on published UI7622243 plus only our adapter files.
- Web export and final Android/iOS exports PASS on isolated snapshot .tools/verify-superapp-fe-7622243. Earlier b38d474 snapshot also passed, then verification was repeated when the other window published UI7622243. Working-tree-wide typecheck initially found plus/minus/chevron icon errors in concurrent uncommitted booking UI; no UI files were changed to bypass those errors.
- First7622243 SSR export reused Metro's earlier snapshot route-context cache and omitted routes present on disk; diagnostic status200 with streaming navigator error was NOT counted as a pass. Giving the snapshot its own TEMP/TMP cache and rebuilding fixed the manifest, all7 SSR tests passed; no navigation/source workaround or shared cache deletion used.
- BE4a06966 isolated git-archive: build0 warnings/errors,71 Customer/DEV checks PASS. No real .env/DB/migrations, working bin/obj preserved.
-7 actual Render boundary checks PASS: health200 after warm-up, unavailable port no HTTP, synthetic host fixture rejected by actual CustomerBearer and remains Guest, fixture lease release observed. No real Customer sign-in/revocation or booking, protecting the other window's test sessions. [Live evidence](2026-12-22-SUPERAPP-live-boundary.json).
- Inherited Expo toolchain audit unchanged14 nodes (12 high/2 moderate/0 critical); no app dependency changes or force fix. Existing11-001 tracking/review29Dec retained. Native exports are not device UAT; real host production UAT remains11-004.

Acceptance for this task is stub+integration doubles with deny-by-default runtime and verified Customer boundary, not an invented host implementation. Final commit/deployed evidence will be appended before DONE.

## Scoped commit and latest parent
The UI window published0dbca52 while work continued. Final verification was repeated against that exact parent plus owned adapter:59 core/API/design +9 SSR =68 targeted FE tests PASS; typecheck/lint/Web/Android/iOS exports PASS using isolated cache. Own code/test files byte-compare equal to the verified snapshot. Commit cc2f09b82650a4fa65745f70d53f32c88452735e contains exactly4 owned files and has parent0dbca52; pushed dev normally. Commit used --only so no other staged work could enter. No UI/routes/assets/package/SESSION/browser-test files modified by this task. Vercel verification pending, no DONE yet.

## DONE — scoped deployment verified
FE dev/origin dev cc2f09b82650a4fa65745f70d53f32c88452735e; parent0dbca52 contains the UI window's already-published work. Own commit has exactly session-store.ts, new session-adapter.ts, superapp-adapter.test.cjs and docs/SUPERAPP-ADAPTER.md (169 additions/5 removals). No UI/routes/assets/package/SESSION/browser-test file entered this commit; no BE source edit. Own code/test bytes match the independently verified snapshot.

Final tests on0dbca52 + adapter:59 core/API/design +9 SSR =68 targeted FE tests PASS, typecheck/lint/Web/Android/iOS exports PASS. Earlier snapshot totals66 were superseded when current booking SSR tests were added by the other window. BE4a06966 build0 warnings/errors and71 Customer/DEV regressions PASS.7 actual Render default/synthetic-host boundary checks passed without real account sign-in/revocation.

Vercel EWgFhfQNDECVbfxR2jbn3e49nBGG Ready/Current source dev/cc2f09b, GitHub Vercel status success.8 final public headless checks PASS: home/booking/account200 and main rendered, no page errors and no Customer API calls from Guest. [Deployment smoke](2026-12-22-SUPERAPP-deploy-smoke.json). Browser used no credential or user profile, closed after checks; no new visible user tab.

Acceptance for02-004 stub/integration doubles met. Real SuperApp production exchange/transport/issuer/revocation agreement stays D-012/11-004, default unavailable; native real-device UAT and inherited Expo toolchain advisories remain Phase11. No claim of actual host UAT or Dispatch/booking readiness from this task. Phase02 complete at4/4; next03-001 evaluates User maps/search/routing while consulting existing Google pickup ETA implementation.
