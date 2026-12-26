# Phase 10-003 — Customer support, cancellation and feedback
26/12/2026 (Asia/Ho_Chi_Minh). Status IN_PROGRESS (DEV activation and UAT outstanding).

## Scope and decision
D-062 owner approved a separate additive CustomerSupportRequests migration on DEV only. Customer routes GET/POST /api/customer/support; authenticated owner plus optional trip ownership; 5–1000 character message, category whitelist, request ID exact replay/atomic insert, conflict on changed payload. GET newest 20 acknowledgement rows only, no content or owner returned. No-store, 10/min, Development + explicit feature flag + migration history. Migration initializer refuses other pending migrations. Existing cancellation details actor/time projected on cancelled trip only; no raw internal reason, no new cancellation fees/refund policy or Driver/Admin logic. Support is a stored DEV report, not a staffed helpdesk or SLA. User draft is memory-only, privacy warning, logout/account switch clears state.

## Source and evidence
- BE Tan a969e300b5173ba6d7421882eead8c9d5cdb1a86, [PR#30](https://github.com/YSuperApp/YMo-BE/pull/30), dev 06396ef056c6076c2a383c67c4159c61af6c2dca verified 2 parents/prior dev+Tan and tree 18dc76d161f38a1f4fafc2405b6c5d089a9c5ef6 identical tested index. Merge tool UNKNOWN but commit present; PR metadata still open, not retried. No CI checks reported. Migration 20261226083314_CustomerSupportRequests is one new table + index only.
- BE Release build 0 warnings/errors. Full xUnit 282/282 (30/30 focused first) with isolated real PostgreSQL 19.0 and Redis 7.4.5; HTTP auth, wrong owner including actual foreign trip, exact replay/concurrent insert, invalid data, gate-off, additive migration and model snapshot, payment/profile/rating regressions.
- FE dev 07ce5ef5ace88554f8153f70b05f1290fc7c8962; tree 5df793065ce67fd85455bf25a32034dd545e5588; lint/typecheck PASS, 141/141 Node suite (default and DEV switch), all-platform exports PASS; Android/iOS bundles only. 2 support browser cases 390/1440 (including lost response retry same key, owner switch, no browser storage), 3 profile, 4 history, 3 rating fixtures PASS. Fixture harness first failed to run browser/bundle DEV switch/static assets, corrected then reran; no test bypass. Vercel deployment pending as of checkpoint.
- Actual Render initial smoke health HTTP200, guest support HTTP404. This does not prove the new SHA is Live; dashboard sign-in required, no environment changes or real feedback writes performed.

## Acceptance remaining
1. Render integration DevT on exact dev SHA; enable only CustomerSupport__Enabled=true and CustomerSupport__MigrateDev=true as owner approved; check runtime migration ready, health, guest GET/POST 401, authenticated synthetic support submission + recover/list, no real user or trip mutation.
2. Vercel deploy exact FE SHA success, public account/history and actual DEV authenticated support smoke; use designated synthetic test account. No production or Driver changes.
3. Only then mark DONE, 38/47 and Phase10 3/3. Paired 09-003/004, map gates and Phase11 remain.
