# Phase 07 — clean merge, deployment and DEV UAT checkpoint (24/12/2026)

Owner requested merge if no remaining conflict and real User–Driver verification. **Merge/deploy successful. Redis blocker resolved at follow-up §5; actual assignment UAT still BLOCKED pending coordinated isolated test assignment (§6 verifies Driver Active and approved quote).** Do not claim completed trip or full Phase07 acceptance.

## 1. Merge reconciliation

- GitHub PR #15: head ac6876c, base bb51c89, mergeable clean. No GitHub Actions runs/commit statuses reported; pinned source local Release 0 warnings/errors, 91/91 xUnit and 36/36 HTTP verification from previous checkpoint (see [Phase07 report](2026-12-24-PHASE-07.md)).
- Checked Quyen e8c8e49 (common ancestor 1f29e3a): three-way merge preview, no textual conflict markers. Driver notification inserts in DispatchBookingService and DriverDispatchService preserve CustomerBookingVersion/cancel logic; Program.cs registrations and snapshot additions do not overwrite ours. This is not a test or merge of Quyen's notification migration. No review submission by Quyền yet; owner authorized clean PR merge. Quyen unchanged.
- [PR #15 merged](https://github.com/YSuperApp/YMo-BE/pull/15) into dev at [7ce08fa](https://github.com/YSuperApp/YMo-BE/commit/7ce08fafed5cb391c1605100fb4f2ea2a2152f99); verified merge parents and exact tree equal to tested Tan ac6876c. Tan fast-forwarded to merge SHA. No new schema or Driver FE change.
- Render YMo-BE-DevT auto-deploy [dep-dcmah73bc2fs73bppul0](https://dashboard.render.com/web/srv-dcktv0ifngtc739c1agg/deploys/dep-dcmah73bc2fs73bppul0): Live exact SHA 7ce08fa. Vercel [BFBe2SZrpFek2BfctzurmqM9HjRz](https://vercel.com/tdrake11s-projects/ymo-fe-user/BFBe2SZrpFek2BfctzurmqM9HjRz): SUCCESS exact FE dev b93131e. No production/main/Quyen app push.

## 2. Live DEV observations

| Check | Actual result |
|---|---|
| Render /health | HTTP 200 Healthy |
| Vercel /booking | HTTP 200; deployment success exact FE SHA |
| Guest Customer active trip and Driver dispatch without auth | HTTP 401 each |
| Customer fare rates | HTTP 200 database source, 9 tiers, available |
| Existing seeded Driver demo login | HTTP 200, exact seeded demo identity verified |
| Driver current session | HTTP 204 — no online session |
| Driver eligibility with its approved demo vehicle | HTTP 200 eligible=true, no issues, face challenge required |
| Driver dispatch state | HTTP 503 DISPATCH_UNAVAILABLE, reproduced |
| Render global dispatch | Dispatch__Enabled=true; Redis and Google Routes variables present; customer-specific dispatch gate absent/default false |
| Redis diagnosis | Existing config is a Render internal endpoint; no corresponding Key Value service visible in project's DEV environment. Free Render Key Value option observed (0 USD/month, 25 MB, 50 connections, no persistence), no resource created/config modified pending explicit user choice. |
| Google live quote/matrix and actual booking | NOT RUN. A live quote request was blocked by execution approval due to possible quota/cost; need scoped owner approval before calling provider. No live trip/assignment/payment created. |

API /health validates database but not Redis. Source RedisDriverPresenceStore converts connection/timeouts to DISPATCH_UNAVAILABLE. The exact missing/invalid internal endpoint cause is not yet proven at network level, so do not claim Redis itself is deleted. Do not bypass Driver face verification or use a synthetic face/video. Existing demo account authenticated solely to verify it was the seeded test identity and read current state/eligibility; no driver session started, no location submitted, no trip received. No real account credentials, tokens, internal Redis connection or personal data saved in workspace.

## 3. Remaining gates

1. Owner chooses existing reachable DEV Redis or explicit creation of free Key Value (no new paid plan). Verify private connection and authenticated Driver dispatch/state returns 200 before customer gate activation. No provider/billing/key change without scope.
2. Approved Driver test account must be signed in and have a legitimate verified active online session and fresh GPS, with no real passengers/other drivers inadvertently involved. Coordinate with Quyền or owner; confirm controlled test time and driver/vehicle class.
3. Owner approves bounded actual Google routes/matrix calls (no additional paid plan/altered billing). Temporary DEV Customer test account and gate should be scoped during agreed UAT, restore/retire safely afterwards. Test same quote-bound request id, search/offer, accept, state, arrival/cancel and expiry; verify both clients same trip, no payment, cleanup.
4. Update acceptance and PROGRESS only after actual controlled UAT; Phase07 remains 0/4 DONE (code and merge complete, runtime blockers). Existing 25/47 overall DONE, 6 BLOCKED (including Phase03 defer), 16 TODO.

No configuration, provider, migration, payment or credentials changed during this checkpoint.

## 4. Follow-up: Redis DEV free requested (24/12)

- Owner approved free Redis only and is preparing a test Driver online. Render Free form selected ymo-redis-dev, Singapore (same region/project as YMo-BE-DevT), $0/month, 25 MB RAM, 50 connections, noeviction, persistence off. Render default project environment labeled Production contains the intended DEV backend; no production app changes.
- Dashboard Create Key Value submissions left form unchanged; no explicit error or success shown, and refreshed project still lists four existing services, no new Key Value. **Provisioning UNCONFIRMED**; do not assume instance exists or point backend at an unverified endpoint. Owner manual completion/confirmation required.
- No paid plan selected, external access, secret, environment variable, redeployment, or backend source changed. No further provider calls, login/session/location writes, trip/assignment/payment or UAT. Prior last-verified dispatch state503 remains. After free instance confirmed, configure internal connection only, verify deploy+authenticated state200, then arrange limited Google approval and actual test Driver session/customer gate, cleanup. Phase07 0/4 DONE; total 25/47 DONE, 6 BLOCKED, 16 TODO.


## 5. Retry from project succeeded; Redis DEV connected and verified (24/12)

- On owner request retry, opened fresh dashboard: project My project had four services, no Redis. New → Key Value from project preselected its default environment. Created ymo-redis-dev (free $0/month, Singapore, 25 MB/50 connections, noeviction, persistence Off). Render status AVAILABLE and external traffic not allowed, zero external IP ranges; internal authentication default off, private workspace network only. Free in-memory data is not durable and may be lost on restart. [Render Key Value](https://dashboard.render.com/r/red-dcmaum68bjmc73flq8vg).
- In YMo-BE-DevT env editor verified 47 env entries before/after unchanged except Dispatch__RedisConnection, internal host matches new service, correct StackExchange.Redis format. CustomerBookings__DispatchEnabled absent/default false. Save, rebuild, deploy succeeded. No other service changed, no public access enabled or paid plan selected, no key or provider change. No internal connection or credentials recorded here.
- Meanwhile Quyền's [PR#17](https://github.com/YSuperApp/YMo-BE/pull/17) had merged to dev [bf78df4](https://github.com/YSuperApp/YMo-BE/commit/bf78df49688526a4e9c3dfdf4cfef2714eb343ba) with notification controllers/services/dispatch insertions and additive DriverNotifications migration (28 files). Verified GitHub dev matches Render [dep-dcmavne8bjmc73flu2ng](https://dashboard.render.com/web/srv-dcktv0ifngtc739c1agg/deploys/dep-dcmavne8bjmc73flu2ng) Live. Agent did not merge PR#17 or modify Quyen/Tan; previous 91 xUnit/36 HTTP results only for tested PR#15 tree, not post-PR17 full suite.

| Live check after Redis redeploy | Result |
|---|---|
| GET /health | 200 |
| Guest GET /api/driver/dispatch/state | 401 |
| Seeded demo Driver login (exact seeded identity verified) | 200 |
| Authenticated GET /api/driver/dispatch/state | **200, enabled=true, offer absent, trip absent** |
| GET /api/driver/sessions/current | 204 (demo offline) |

Redis runtime blocker cleared: no more DISPATCH_UNAVAILABLE on verified state call. No session started, location submitted, face verification bypassed, trip, real assignment or payment created; no Google provider calls. Owner preparing legitimate online Driver, need bounded Google approval plus coordinated actual User–Driver UAT and current integrated regression. Keep customer gate false until test agreed. Phase07 0/4 DONE, 25/47 total DONE, 6 BLOCKED,16 TODO.

## 6. Owner Google approval, current integrated regression and live Driver readiness (24/12)

- Owner confirmed the seeded demo Driver, approved scoped Google Routes DEV calls and provided a public landmark for controlled UAT. Exact GitHub dev bf78df49688526a4e9c3dfdf4cfef2714eb343ba (tree a27539a732f88eecb2d30871ce832cd921a239a2) fetched into detached isolated worktree; no modifications to Tan/Quyen/main or application code. Fresh loopback PostgreSQL 17 and Redis 8, NuGet restore, Release build **0 warnings/errors**, **103/103 xUnit (0 skipped)** including new PR#17 notification tests and Phase07 dispatch, **36/36 Customer booking HTTP** synthetic JWT/route. All local databases isolated; no actual DB data in fixtures.
- Authenticated seeded Demo login200, exact seeded identity. First current session200 IsOnline=false, Status=4 Closing, no EndedAt, WAITING_FOR_AUTHORITATIVE_TRIP_SUMMARY; dispatch state200 enabled=true, no offer/trip. Actual Render heartbeat timeout90/monitor sweep15; no explicit DriverTrips__Provider env row, source default Database. Filtered logs did not establish root cause. On recheck current session200 **IsOnline=true, Status=1 Active, no EndedAt or pending reason**. No session start/stop, face, heartbeat or GPS mutation by agent; login updates normal demo login metadata.
- One owner-approved actual guest quote POST, public Tôn Đức Thắng University → Crescent Mall, TWO_WHEELER, HTTP200, route 2,872m / 530s / encoded polyline, authoritative database fare 17,232 VND. Guest preview only; no quote token/credentials recorded, no actual pickup matrix/booking/assignment, no change to key or billing.
- CustomerBookings__DispatchEnabled still absent/default false. Need confirmation isolated intended demo Driver (no unrelated candidate), temporary controlled account/gate and actual two-client offer/accept/cancel evidence. A backend redeploy can restart volatile heartbeat tracking; verify driver online/GPS again after deploy, no bypass. Phase07 0/4 DONE; total25/47 DONE,6 BLOCKED,16 TODO. Do not claim active session guarantees fresh GPS/assignment.

## 7. Two Render DEV services — newly disclosed topology risk

Owner permitted temporary controlled test and explained there are two separate Render DEV BE deployments (Tân and Quyền). Actual other endpoint, deployed commit, DB/Redis identity, and Driver app API target are not yet verified. Source check on dev bf78df4:

- FE User uses EXPO_PUBLIC_API_BASE_URL (previous verified deployment targets Tân); Driver main 7e72bc7 reads EXPO_PUBLIC_API_URL at login and app calls its configured base. Do not infer actual compiled Driver URL from source.
- DriverConnectionTracker singleton ConcurrentDictionary LastSeen/ClosingIntent is process-local. DriverSessionMonitor on every BE process queries all DB open sessions; TimeoutAt uses last seen or session.StartedAt. If two instances share DB but heartbeat only reaches one, other monitor can fence an otherwise active session. Customer dev session registry also process-local, quote uses ASP.NET DataProtection (shared durable keys not configured by source), SignalR no distributed backplane in source. Dispatch Redis store uses configured Redis/prefix; distinct stores prevent shared GPS/offer state. Worker runs per instance if Dispatch enabled; existing DB locking is not proof of safe multi-instance orchestration.
- Thus two BE dev services can run independently with isolated databases/Redis; integrated user/driver testing should target one service and one session monitor for the integration DB. Sharing only PostgreSQL or only Redis is insufficient. Closing observation from §6 is consistent with but does not prove the competing-monitor hypothesis.
- No env/account/gate changed, no trip/Google pickup matrix or new provider call, no other Render service accessed or altered. Need other URL, actual Driver client API target and DB/Redis isolation/operator coordination before one real test; no public Redis exposure, no destructive DB changes. D-053 proposed pending confirmation, Phase07 0/4 acceptance / overall25/47.

### 7.1 Owner confirmed topology; both public APIs reachable

- Owner confirms same PostgreSQL shared by Tan and Quyen but distinct Redis instances; actual Driver phone endpoint https://ymo-be-quyen.onrender.com, previously verified User deployment points https://ymo-be-devt.onrender.com. No actual credentials or internal endpoints requested.
- Read-only public probes: both /health 200, both /api/customer/quotes/rates 200, both guest /api/driver/dispatch/state 401. This does not prove Redis health on Quyen or exact code deployment. GitHub dev bf78df4 and Quyen a2bba04d144566abbcc756f21bdb07968516d170 have identical tree a27539a7; no branch change, live Quyen SHA not observed. No Google provider call or authenticated Driver query to unintended backend.
- Condition confirmed for cross-service risk: User quote/create on Tan and Driver GPS/inbox on Quyen cannot rely on same Redis; dual monitor can close shared DB session if heartbeat is process-local. Do not open private Redis or unilaterally suspend service. Option A: choose Tan integration (already validated), point Driver build here and coordinate Quyen isolation/pause. Option B: choose Quyen integration (Driver already here), verify its deployed SHA/config and point test User here, coordinate pause/isolation of Tan. Long-term separate personal dev DB/Redis and single integration environment; distributed scale-out requires shared state/keys/backplane and coordination. Await owner choice, permission for affected DEV service downtime and colleague coordination; no new config/booking/assignment/payment changes. Phase07 remains BLOCKED, 25/47 DONE.
