# Roadmap YMo User — 12 Phase

Baseline 22/12/2026. Đây là nguồn trạng thái task chính, không phải công việc đã triển khai toàn bộ. Task ID cố định; bổ sung task bằng mã mới, không đổi mã lịch sử.

Trạng thái: TODO = chưa bắt đầu; IN_PROGRESS = đang thực hiện; BLOCKED = có phụ thuộc/lỗi không thể tiếp tục; DONE = đạt toàn bộ acceptance + bằng chứng. Nếu mới đạt một phần, giữ IN_PROGRESS hoặc BLOCKED. Phase DONE khi tất cả task DONE. Mỗi task cần WORK-LOG và evidence ở thời điểm đổi DONE. Ưu tiên thứ tự dependency, có thể làm task độc lập khi task khác bị block. Các provider/hợp đồng/chi phí chưa chốt không được coi là triển khai thật.

## Phase 00 — Khởi tạo quản trị dự án

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 00-001 | Rà soát source và nhánh | Workspace | - | DONE | Snapshot repo/HEAD, convention BE, boundaries FE/Driver; docs/01-PROJECT-SCOPE.md |
| 00-002 | Tạo bộ tài liệu, roadmap, thương hiệu | Workspace | 00-001 | DONE | Workspace chứa AGENTS, architecture, contracts DRAFT, roadmap, log/report, logo đúng YMo |
| 00-003 | Xác minh môi trường triển khai DEV | FE+BE | 00-001 | DONE | Branch/deployed SHA verified; FE clean install/lint/typecheck/web export + 4 HTTP tests PASS; BE build PASS; Render health 200; Vercel root/deep link/assets 200, unknown route 404, browser smoke PASS. FE fce68b7; [evidence](../reports/2026-12-22-DEV-BASELINE.md). CORS issue tracked for 01-004. |
| 00-004 | Thống nhất contract Customer–Driver và phạm vi shared files | BE + phối hợp | 00-001 | DONE | Tân xác nhận trực tiếp mapping/eligibility/ranking/ownership/data boundaries; thống kê Driver do Quyền, Dispatch daily count riêng (D-022); quy tắc cấm linkage lịch sử đã được D-049 thay thế, reuse assignment-session hiện có. Source review + decision/link checks PASS; exact API/event theo Phase 07/08. [alignment](../docs/06-USER-DRIVER-ALIGNMENT.md) |

## Phase 01 — Nền tảng FE universal

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 01-001 | Baseline Expo/Router, toolchain và test | FE | 00-003 | DONE | SDK/Router giữ nguyên; lint/typecheck + 4 HTTP tests + dependency check PASS; web build/DEV same-SHA evidence; Android/iOS bundle export PASS; native/test-runner plan trong FE docs/FOUNDATION.md. Không claim native install/device UAT. [evidence](../reports/2026-12-22-FE-FOUNDATION.md) |
| 01-002 | Brand, design system và layout responsive | FE | 00-002;01-001 | DONE | Logo gốc + tokens light/dark + safe area/navigation + loading/empty/error/disabled; lint/typecheck, 7 tests, 3 platform exports PASS; browser 5 widths + keyboard, audit 100; Vercel Ready dev/d11e3f1 đúng SHA, HTTP/browser smoke PASS. [evidence](../reports/2026-12-22-BRAND-FOUNDATION.md) |
| 01-003 | Platform adapters và navigation shell | FE | 01-001 | DONE | Shared routes + thin feature screens; web/native tab & splash adapters; deep URL/current-tab/404 tests, Back/Forward + mobile keyboard PASS; lint/typecheck, 10 tests, Web/Android/iOS exports PASS; Vercel Ready dev/fd2ef7a, HTTP/browser PASS. Native OS linking/device UAT Phase 11. [evidence](../reports/2026-12-22-NAVIGATION-FOUNDATION.md) |
| 01-004 | API layer, cache và lỗi kết nối | FE | 01-001;00-003 | DONE | Env/typed decoder/error/deadline/cancel/GET retry/public cache;36 tests/lint/typecheck/build PASS. Render exact FE origin Live, CORS/preflight/JWT/negative-origin PASS. Vercel public base URL saved, MFA completed by owner, redeploy HLh3fd8w2YwuJ4YDkpdc38uCx8pA Ready dev/da49b7c;9 HTTP smoke checks + browser PASS. No BE/Driver source edits. [evidence](../reports/2026-12-22-API-FOUNDATION.md) |

## Phase 02 — Customer session & SuperApp adapter

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 02-001 | Customer identity/policy và data mapping | BE | 00-004 | DONE | CustomerBearer/Customer policy + case-sensitive issuer/subject ownership, DTO riêng; build0 warnings/errors +34 checks PASS. Owner-approved one-line Program registration; [PR#1](https://github.com/YSuperApp/YMo-BE/pull/1) merged dev42b7042, Tan synchronized. Render dep-dcl2ldgn74is73cm2aeg Live exact SHA;7 health/Customer fail-closed/Driver/CORS checks PASS. No DB/Driver changes; DEV issuance02-002. [evidence](../reports/2026-12-22-CUSTOMER-IDENTITY.md) |
| 02-002 | DEV session server-gated | BE | 02-001 | DONE | PR#4/dev3d6252a; owner configuration deployed Live dep-dcl3qqvlk1mc73f415pg.71 local +16 enabled runtime checks PASS: issuance/identity, expiry, re-login/logout/revocation, Driver denial and spoof rejection; all verification tokens revoked. [evidence](../reports/2026-12-22-DEV-CUSTOMER-SESSION.md) |
| 02-003 | Auth/session provider và Guest/DEV UX | FE | 01-004;02-002 | DONE | FE dev b38d474, Vercel A9gHZeJ573FBAEtVxoykL9WKFChp Ready exact SHA.51 local tests/builds,7 real FE-store→Render checks,25 real browser checks (300s expiry/offline/logout/reload),5 widths/light-dark and10 final public HTTP checks PASS. Memory-only sessions; no extra route. Native device UAT Phase11. [evidence](../reports/2026-12-22-FE-CUSTOMER-SESSION.md) |
| 02-004 | SuperApp contract stub & integration test doubles | FE+BE | 02-001;02-003 | DONE | Default-unavailable port + REST-validated lease/revoke boundary;15 host doubles tests.68 targeted FE checks/typecheck/lint/Web+native exports PASS; BE4a06966 build +71 auth checks and7 live boundary checks PASS. FE dev cc2f09b, Vercel Ready exact SHA +8 browser smoke checks. No UI edits; D-012/11-004 production host remains open. [evidence](../reports/2026-12-22-SUPERAPP-ADAPTER.md) |

## Phase 03 — Trang chủ, bản đồ, vị trí

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 03-001 | Spike và chốt map/search/routing provider | FE+BE | 00-003 | DONE | Owner selected Google (D-032/D-033); VN/pricing/quota/terms/platform-key/SDK58 review complete, config and all-platform bundle checks PASS. Evidence reports/2026-12-23-GOOGLE-MAPS.md. Real render/Billing/native UAT tracked03-002/11, not claimed passed. |
| 03-002 | Bản đồ Web/Native + GPS permission/fallback | FE | 03-001;01-003 | BLOCKED | D-043 owner hoãn Maps JS Web Permission Denied và native signed device UAT, không chặn core. FE dev7b82d69: Google Embed route live PASS; picker/GPS/manual fallback fixtures + Android/iOS bundle PASS; chưa full provider/device. Tracking follow-up FE dev0b78f0f: owner approved OSM GPS-only modal Web DEV; 121 Node, OSM fixture, all-platform export PASS; Google SDK/Embed fixtures PASS prior9fa0b90. Google booking/key/Billing giữ nguyên; actual GPS/tiles, signed-device UAT và Maps JS authorization còn mở. |
| 03-003 | Địa điểm, geocoding và tìm kiếm | FE+BE | 03-001;01-004 | BLOCKED | D-043 owner hoãn live reverse HTTP503/BILLING_REQUIRED và live pin/native. Autocomplete/details live, selected stops và manual/GPS/pin fallback fixtures PASS; giữ gate chưa đạt, không chặn core Phase04. |
| 03-004 | Trang chủ map-first và chọn điểm đến | FE | 03-002;03-003 | DONE | D-043 nghiệm thu core: Home 2 pin 44px, anchored popup, 17 widths, live Places→booking→Embed PASS; FE dev7b82d69 và Phase04 bdacd0b. Google SDK/reverse/native gate hoãn tại03-002/003/11; không claim full live native. |

## Phase 04 — Điểm đón và tuyến đường

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 04-001 | Chọn/xác nhận điểm đón và điểm đến | FE | 03-004 | DONE | FE devbdacd0b Vercel SUCCESS, validate và exact coordinate, sửa/restore draft + return Home, native picker drag code, 101/101 node + browser 5 widths (Embed/SDK fixtures), public correct selected stops PASS. Native/real Maps JS UAT deferred D-043. |
| 04-002 | Routing provider và typed route contract | FE+BE | 03-001;04-001 | DONE | BE PR#11 dev/Tan e6be7e5: Customer route preview POST, bounded Google Routes typed metrics/polyline, no-route/429/503, shared budget, 83 route +102 Places checks/build PASS. Render actual TWO_WHEELER HTTP200 1281m/401s with geometry; FE actual DRIVE 20.8km/41min; no Driver/DB/key/Billing changes. |
| 04-003 | Hiển thị lộ trình và chỉnh sửa điểm | FE | 04-002 | DONE | FE bdacd0b Vercel SUCCESS; real Places→booking→Google Embed + DRIVE distance/time PASS; car4→car7 giữ tuyến; route path/fit and stale edit/no route/429/503/retry fixtures 10 cases, 6 booking/5 Places regressions. Android/iOS bundles PASS; signed/native and Web SDK live gate deferred D-043. |

## Phase 05 — Loại xe và giá dự kiến

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 05-001 | Vehicle service contract và giá cước | BE + phối hợp | 00-004;04-002 | DONE | SeatCount exact 4/7; revised 9 progressive tiers and min 2km D-047 supersede D-045; DB live verified after seed flag disabled, no Driver workflow edits; boundary/mapping/PG tests PASS. |
| 05-002 | Quote API authoritative | BE | 05-001 | DONE | BE PR#12 merged dev fdaa3a6; 63 quote checks PASS; actual Render rates and ONE TWO_WHEELER quote HTTP200, TTL/tamper/route/service validation fixtures. |
| 05-003 | UI chọn loại xe/quote | FE | 05-002;04-003 | DONE | FE dev2895949 Vercel SUCCESS; selected-mode real fare, car4/7 reuse, stale/expiry/errors, 5 widths PASS; excludes live driver availability and pickup ETA until Phase07. V2 FE dc1eb9f separate Car4/7 fares and min metadata. |
| 05-004 | Quote integration tests trên DEV | FE+BE | 05-003 | DONE | Render actual 1,281m/6,405 VND; Vercel actual 20.9km/286,895 VND Car4/7. 63 BE +185 regression +105 FE checks PASS; Web expiry fixture PASS; native exports only, D-043 deferred. [Phase05 report](../reports/2026-12-24-PHASE-05.md). |

## Phase 06 — Đặt xe: xác nhận, thanh toán/ưu đãi

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 06-001 | Trip/booking model và state transition | BE | 00-004;05-002;02-001 | DONE | PR#14 DEV bb51c89; additive metadata/SeatCount/version, PendingDispatch isolated, migration PG16 + real DEV. No new DriverSessionId or Trip–Session table; existing assignment relationship owned by Driver left unchanged. |
| 06-002 | Create/active/detail/cancel API | BE | 06-001 | DONE | Owner-bound quote, per-owner transactional lock, nonce and idempotent request; get/active/cancel scoped. 36 isolated HTTP/PG checks + 11 live DEV checks PASS. |
| 06-003 | Xác nhận booking, phương thức thanh toán/ưu đãi | FE+BE | 05-004;06-001 | DONE | D-048 DEV cash-record only; no charge, online, wallet, promo, schedule or dispatch. Server validates; explicit confirmation and pending-state UI. |
| 06-004 | Đặt xe FE và API E2E | FE+BE | 06-002;06-003;02-003 | DONE | Core DEV scope D-043/D-048. Vercel actual authenticated quote→create→pending→cancel→logout PASS; isolated lost-response recovery single POST, concurrent identical request/cancel, active fetch PASS. 107 node, lint/typecheck, web/native exports, 6 guest layouts PASS. Signed-device resume remains deferred. [Report](../reports/2026-12-24-PHASE-06.md). |

## Phase 07 — Tìm và ghép nối tài xế

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 07-001 | Dispatch contract với Driver và gateway | BE + phối hợp | 00-004;06-001 | DONE | DONE core DEV theo D-054; D-049 retains TripAssignment.DriverSessionId, assignment inserted only on manual/automatic acceptance. PR#15/#17, 103/103 xUnit +36 HTTP on bf78df4; owner confirms actual User–Driver acceptance 26/12. [Evidence](../reports/2026-12-26-PHASE-07-OWNER-UAT.md). |
| 07-002 | Dispatch orchestration/idempotent assignment | BE + phối hợp | 07-001;06-002 | DONE | DONE core DEV theo D-054; exact class, ranking, locked accept, timeout/reject/cancel implemented and prior isolated tests PASS. PR#18/#19 fixed online sessions and new booking Searching; owner confirms actual driver accepted a customer trip. Separate live negative-case/auto-accept evidence not supplied; track regression in Phase11. |
| 07-003 | Tìm kiếm, không có tài xế, retry/đổi xe/hủy | FE | 07-002;06-004 | DONE | DONE core DEV theo D-054; FE dev b93131e had 109 Node/lint/typecheck/exports + Chromium fixtures PASS; owner confirms User receives driver information after acceptance. Current source dev 6b17fbb still renders assigned driver/vehicle summary. Unmatched/retry/cancel regression fixtures remain historical, not independently re-run in this checkpoint. |
| 07-004 | Customer ↔ Driver dispatch DEV UAT | FE+BE + phối hợp | 07-003 | DONE | DONE core DEV / owner UAT confirmed 26/12 (D-054): Driver received and accepted trip, User received driver information. Actual integration test confirmed by team, not re-run by agent; exact tested SHA, topology and separate auto/reject/timeout/cancel traces not supplied. D-053 remains non-blocking architecture risk for Phase08/11. [Evidence](../reports/2026-12-26-PHASE-07-OWNER-UAT.md). |

## Phase 08 — Theo dõi chuyến và realtime

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 08-001 | Trip event/SignalR hub & authorization | BE | 07-002 | DONE | Customer/group scoped, sequence/version, auth/ownership, no data leak |
| 08-002 | Driver trip status/location wiring | FE+BE + phối hợp | 08-001;07-004 | DONE | Arrived/start/complete do actor hợp lệ; driver position và state theo contract; core DEV owner confirmed D-056, map/device/ca biên defer Phase11 |
| 08-003 | Tracking UI và app resume/reconnect | FE | 08-001;08-002 | DONE | REST snapshot + SignalR, duplicate/out-of-order, mất mạng, không mất active trip; core DEV owner confirmed D-056, map/device/ca biên defer Phase11 |
| 08-004 | Realtime DEV UAT & regression | FE+BE | 08-003 | DONE | Cả customer/driver đúng state, unauthorized isolation, reconnect, tracking smoke; core DEV owner confirmed D-056, map/device/ca biên defer Phase11 |

## Phase 09 — Hoàn thành, thanh toán và đánh giá

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 09-001 | Chốt payment provider/policy | FE+BE | 06-003 | DONE | Phương thức MVP, giá cuối, payment/refund/cancel rules; quyết định owner, credentials DEV nếu cần |
| 09-002 | Payment service/status/idempotency | BE | 09-001;08-002 | DONE | Provider verification theo phương thức; retry/duplicate/fail; payment state độc lập trip; core cash-only D-057, 37 xUnit, Render Live PR#26 |
| 09-003 | Payment UI/receipt/recovery | FE | 09-002;08-003 | BLOCKED | Implemented, isolated cash receipt/recovery tests PASS; real DEV authenticated latest/detail/history match, 4 Completed but 0 Paid, legacy latest Pending. Need controlled paired new cash-completed test with owner/Quyen, confirm server fare/PaidAt/recovery; no backfill. [UAT runbook](../reports/2026-12-26-PHASE-11-UAT-PREPARATION.md) |
| 09-004 | Rating API/UI và DEV verification | FE+BE | 09-003 | BLOCKED | Implemented/DEV migration ready, 282 xUnit regression + rating UI normal/retry/unpaid fixture PASS; actual unpaid receipt canRate=false. Await qualifying Paid completed synthetic trip and test-driver aggregate verification by owner/Quyen; no real rating writes. [UAT runbook](../reports/2026-12-26-PHASE-11-UAT-PREPARATION.md) |

## Phase 10 — Lịch sử, hồ sơ, hỗ trợ

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 10-001 | History/detail/rebook contract và UI | FE+BE | 09-004 | DONE | Core criteria PASS: 277 xUnit, 131 Node, 4 browser fixtures, exact DEV SHA; auth live history/rebook bổ sung Phase11. [Report](../reports/2026-12-26-PHASE-10-HISTORY.md) |
| 10-002 | Customer profile/settings và quyền riêng tư | FE+BE | 02-003;10-001 | DONE | Core: migration owner approved ready, 280 xUnit, 137 Node, profile 3 + regression 7 browser fixtures, exact DEV SHA + guest auth smoke; auth live profile UAT Phase11. [Report](../reports/2026-12-26-PHASE-10-PROFILE.md) |
| 10-003 | Hỗ trợ/hủy chuyến/feedback và regression | FE+BE | 10-001;10-002 | DONE | D-062/D-063: additive support migration ready, both dedicated flags removed; owner receipts/idempotency/trip ownership, authoritative cancellation, privacy/help UI. 282 xUnit +141 Node, lint/typecheck, all exports, 12 browser fixtures PASS. BE dev f27e220 exact Render Live; FE dev 07ce5ef Vercel SUCCESS. Real DEV FE-client support UAT 13/13 PASS: write, idempotent retry/conflict, fresh login persisted receipt, guest rejection/logout. Full live UI/native UAT Phase11. [Report](../reports/2026-12-26-PHASE-10-SUPPORT.md) |

## Phase 11 — UAT, mobile builds và tích hợp

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 11-001 | Full web/backend UAT và security regression | FE+BE | 10-003;08-004;09-004 | IN_PROGRESS | Independent prep: DEV guest/CORS10/10, authenticated history/receipt read PASS, 282 BE+141 FE+12 fixture cases, SDK58 patch/audit0/doctor20/20 D-064, FE dev 5f57a92 Vercel SUCCESS and public HTTP 4/4. Full paired paid/rating and authenticated browser/profile/rebook/negative ownership UAT still blocked on 09-004/test account coordination. [Report](../reports/2026-12-26-PHASE-11-UAT-PREPARATION.md) |
| 11-002 | Android EAS development/preview build & real device | FE | 11-001;01-003 | TODO | Build ID, Android permission/map/notification nếu scope, app resume, smoke & issues |
| 11-003 | iOS EAS development/TestFlight & real device | FE | 11-001;01-003 | TODO | Build ID, iOS permissions, tracking, release checks, smoke & issues |
| 11-004 | Kiểm chứng integration SuperApp + auth production | FE+BE + phối hợp | 02-004;11-001 | TODO | Host contract thật, session exchange, revoke; standalone auth nếu phát hành riêng; BLOCKED khi host/account thiếu |
| 11-005 | Store readiness, báo cáo bàn giao và go/no-go | FE+BE | 11-001;11-002;11-003;11-004 | TODO | Privacy/app signing, policies, test evidence, official approval; không publish production khi chưa được giao |

