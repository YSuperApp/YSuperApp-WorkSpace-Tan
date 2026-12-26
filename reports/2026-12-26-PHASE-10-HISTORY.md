# Phase 10-001 — Lịch sử, chi tiết và đặt lại chuyến (26/12/2026)

## Phạm vi
User yêu cầu tiếp bước kế khi Phase09 receipt/rating đã triển khai DEV, chưa paired live UAT. Implement 10-001 theo core scope; giữ 09-003/004 IN_PROGRESS. Không đổi schema/Driver/DriverSessionId, tariff, key, billing, payment provider hoặc production.

## Contract và UI
- GET /api/customer/trips/history?limit=20&cursor=... (1..50, default 20); no-store, Customer policy, DEV booking gate; issuer+subject + quote-bound + terminal Completed/Cancelled/Unmatched. Stable descending CreatedAt/Id cursor full timestamp precision and GUID; malformed cursor/limit 400; independent owner predicate; projection one bounded list query, not loading assignment, driver, GPS, quote, IP or session data. Active trips remain on booking screen.
- GET /api/customer/trips/history/{id} with same predicates; 404 non-owner/non-terminal/legacy/missing; detail reuses server trip/receipt/rating fields and allows only previous valid distinct stop coordinates. No data mutation in either request.
- History tab shared Expo Web/Android/iOS: guest login, loading, empty, error/retry, paginated cards, detail, completed cash receipt/rating. Not charged labels for cancelled/unmatched use prior estimated fare. Old driver/receipt when available, not current GPS. Rebook exact two stops and prior service only, fresh route + authoritative quote and normal explicit confirmation; duplicate quote rejected server, active booking not bypassed. No old quote/price/assignment copied. Rebook history private draft is memory-only bound to session; clears on logout/new session, doesn't prefill home input, no addresses in URL/sessionStorage or logs.
- No new package/migration/config change; no use of real driver data.

## Evidence
| Item | Result |
|---|---|
| BE source | Tan 3cbe087be041f0d746b9b61477c03fd35d840f2f, staged tree bfaed7966d9facd56ac787a63330a71a045ad79b; [PR #28](https://github.com/YSuperApp/YMo-BE/pull/28) merged dev 0b4e4bd563fa1a2a27dd7678e399e10d0610e26c, confirmed dev ref |
| Backend | Release build, 277/277 xUnit (PostgreSQL17.12 + Redis7.4.5 isolated); ownership same subject different issuer, legacy/active exclusions, timestamp tie pagination, invalid bounds/cursor, foreign cursor/detail, exact points, no read writes, consumed quote rejected & explicit new quote creates new test trip |
| Render | [YMo-BE-DevT Live](https://dashboard.render.com/web/srv-dcktv0ifngtc739c1agg/deploys/dep-dcnmtce1egvs73al515g) exact 0b4e4bd SHA displayed; health200; unauth history and zero-GUID history detail 401; no actual trip mutation |
| FE | dev 36dd204b23120839bf4d3da9f80e9fc01a5316ba, staged tree 7f9be0b1e5ad463d12ff3d9380c84e981486a880; [Vercel deployment](https://vercel.com/tdrake11s-projects/ymo-fe-user/32TDyC4gCKx5qkqE26VkUbbyCBaa) SUCCESS exact SHA; public /history HTTP200, new guest markup verified |
| FE checks | Lint/typecheck, 131/131 Node; Web/Android/iOS exports exact worktree. Initial export resolved wrong worktree via node_modules symlink; invalid build discarded, fresh real local dependencies and clear rebuild, SSR /history verifies new guest markup |
| Browser | 4 history fixture scenarios mobile390/desktop1440/empty/retry (including pagination and detail), fresh quote 82k vs prior 84k, zero booking POST, private draft logout/home guard; plus 3 rating fixture regressions normal/lost-response/unpaid. Synthetic HTTP fixture, not real Google/driver/customer records |

## Acceptance and next step
10-001 DONE core scope: acceptance criteria paging, ownership, detail, rebook with new fare, empty/error verified in isolated business and browser tests, exact source deployed and public DEV smoke. Actual authenticated shared DEV history/rebook/UAT still unverified; add to Phase11 together with 09-003/004 paired cash receipt/rating UAT. Signed native device not tested; exported bundles only. No real ride, rating, provider requests or changes to shared schema during agent tests.
36/47 DONE, 2 IN_PROGRESS, 2 BLOCKED (D-043), 7 TODO. Next 10-002 customer profile/settings/privacy.
