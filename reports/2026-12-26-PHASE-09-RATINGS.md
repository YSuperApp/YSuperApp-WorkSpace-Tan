# Phase 09 — Receipt regression + driver ratings (26/12/2026)

## Scope & decision
- 09-001/002 remain DONE cash-only MVP (D-057), driver collects cash before completing. 09-003/004 IN_PROGRESS pending paired live acceptance, not missing implementation.
- Tân explicitly confirmed agreement with Quyền and authorized additive DEV migration (D-059). No production, no online payment, no Driver wallet/commission/session/statistics changes. Retain TripAssignment.DriverSessionId and existing assignment semantics.

## Implemented
- Add `CustomerTripRatings` (one immutable row per trip; unique trip key, stars 1–5, optional trimmed comment max 500), migration `20261226031711_CustomerTripRatings` creates only table, constraints and indexes. No backfill or alteration of existing columns.
- `POST /api/customer/trips/{id}/rating`: authorized quote-bound owner trip, completed trip + one completed assignment + cash Paid/PaidAt. Other owner 404, unauthorized 401, not eligible/conflict rejected; exact retry returns same stored rating. Lock trip then DriverProfile, update existing AverageRating/RatingCount within same transaction as insert. Preserve old aggregate at available precision, zero-count baseline excludes default 5, use stored baseline/exact new sum to avoid repeated rounding, reject unexpected aggregate drift rather than overwrite.
- Receipt GET adds optional CanRate/Rating; works with old receipt and feature disabled/migration absent. FE shared rating card, 1–5 stars, optional comment, submit gating, no duplicate or premature rating, restore saved canonical rating on app reopen/lost response/409.
- Rating gate defaults off, requires Development + booking enabled + migration applied. Migration gate defaults off and applies only exact sole pending rating migration; will not apply unrelated pending migrations.

## Source, checks and deployment
| Area | Evidence |
|---|---|
| Backend source | [PR#27](https://github.com/YSuperApp/YMo-BE/pull/27), Tan 1b1a2d089f44004d8fc31565b836540af3595b75, merged dev 41671f89847ec592df076ca717fc465e169ce37a; exact staged source tree 119d1096c4bbcae39ed72970a235b0d97abf29e2 |
| Backend tests | Release 0 warnings/errors; full 275/275 xUnit with isolated real PostgreSQL17.12 and Redis7.4.5; exact retry/conflict, ownership, no premature rating, simultaneous same-trip/driver ratings and historical aggregate preservation exercised |
| FE source | dev 95ce2e16ce595ddfdc82b7d6abe3acd2e67eb119, staged tree 7ed7a6c6ee82776e0062f4850aead584e6d556ec |
| FE tests | 124/124 Node; lint/typecheck; Web/Android/iOS exports all PASS (not signed device builds). Browser fixtures normal submit and restore, lost response recovery, unpaid lock all PASS; simulated completed trips only |
| Render DEV | [Live deployment](https://dashboard.render.com/web/srv-dcktv0ifngtc739c1agg/deploys/dep-dcnmmslckfvc73edv97g), exact 41671f89847ec592df076ca717fc465e169ce37a. Added CustomerRatings__MigrateDev=true and CustomerRatings__Enabled=true, no other env edits. Runtime log 14:24:12 displayed: “Customer rating DEV migration: ready”. /health HTTP200, guest zero-GUID rating POST HTTP401. No real trip/rating mutation |
| Vercel DEV | [Deployment](https://vercel.com/tdrake11s-projects/ymo-fe-user/5J4un5CPh6bHERVM4WNxE2LXCRSG), GitHub combined status Vercel SUCCESS exact 95ce2e16ce595ddfdc82b7d6abe3acd2e67eb119, public /booking HTTP200 |

## Remaining acceptance
1. Pair test User and Driver on integrated DEV. Request and accept controlled ride, arrive/start; collect cash before marking complete; no real monetary collection required for fixture test.
2. Check receipt shows server quote, cash and Paid, completed/paid timestamps; refresh/reopen and verify same receipt. Do not edit real rides.
3. Submit one rating on test driver, verify canonical values, refresh and ensure one rating only; check DriverProfile count +1 and mathematically correct average, no assignment/session/finance workflow changes. Include negative/retry scenarios using controlled test accounts as needed; no actual shared rating written by agent yet.
4. Keep paired UAT and signed-device verification separate. After acceptance, mark 09-003/004 DONE and continue Phase10 history/detail/rebook. Online payment is deferred; D-043 maps/native and D-053 topology limitations remain tracked.

Current project tally: 35/47 DONE, 2 IN_PROGRESS (09-003/004), 2 BLOCKED (D-043), 8 TODO.
