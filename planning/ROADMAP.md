# Roadmap YMo User — 12 Phase

Baseline 22/12/2026. Đây là nguồn trạng thái task chính, không phải công việc đã triển khai toàn bộ. Task ID cố định; bổ sung task bằng mã mới, không đổi mã lịch sử.

Trạng thái: TODO = chưa bắt đầu; IN_PROGRESS = đang thực hiện; BLOCKED = có phụ thuộc/lỗi không thể tiếp tục; DONE = đạt toàn bộ acceptance + bằng chứng. Nếu mới đạt một phần, giữ IN_PROGRESS hoặc BLOCKED. Phase DONE khi tất cả task DONE. Mỗi task cần WORK-LOG và evidence ở thời điểm đổi DONE. Ưu tiên thứ tự dependency, có thể làm task độc lập khi task khác bị block. Các provider/hợp đồng/chi phí chưa chốt không được coi là triển khai thật.

## Phase 00 — Khởi tạo quản trị dự án

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 00-001 | Rà soát source và nhánh | Workspace | — | DONE | Snapshot repo/HEAD, convention BE, boundaries FE/Driver; docs/01-PROJECT-SCOPE.md |
| 00-002 | Tạo bộ tài liệu, roadmap, thương hiệu | Workspace | 00-001 | DONE | Workspace chứa AGENTS, architecture, contracts DRAFT, roadmap, log/report, logo đúng YMo |
| 00-003 | Xác minh môi trường triển khai DEV | FE+BE | 00-001 | TODO | Xác minh branch mapping, local build baseline, Render /health và Vercel smoke, ghi SHA/kết quả |
| 00-004 | Thống nhất contract Customer–Driver và phạm vi shared files | BE + phối hợp | 00-001 | IN_PROGRESS | Tân chốt Car4=4/Car7=7 và Trip không có DriverSessionId; phiên chỉ tổng số chuyến/tổng thời gian, không bảng nối Trip–Session (D-020); chờ hai bên thống nhất owner Trip/dispatch + gateway aggregate (D-021); ranking auto-accept D-019/offer/location/realtime ở Phase 07–08; [contract](../docs/06-USER-DRIVER-ALIGNMENT.md) |

## Phase 01 — Nền tảng FE universal

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 01-001 | Baseline Expo/Router, toolchain và test | FE | 00-003 | TODO | Giữ SDK tương thích, lint/typecheck/build web baseline; kế hoạch native, test runner |
| 01-002 | Brand, design system và layout responsive | FE | 00-002;01-001 | TODO | Logo đúng, UI tokens, safe area/desktop navigation, loading/error; test 3 kích thước |
| 01-003 | Platform adapters và navigation shell | FE | 01-001 | TODO | Route screen tách UI/logic hợp lý, Web/iOS/Android skeleton, deep links; không file monolith |
| 01-004 | API layer, cache và lỗi kết nối | FE | 01-001;00-003 | TODO | Base URL theo env; typed client, timeouts, lỗi, retry hợp lý; không hardcode token; tests |

## Phase 02 — Customer session & SuperApp adapter

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 02-001 | Customer identity/policy và data mapping | BE | 00-004 | TODO | Customer scheme/policy tách Driver/Admin, ownership, mapping stable subject; missing/wrong-role tests |
| 02-002 | DEV session server-gated | BE | 02-001 | TODO | Dev-only accounts, fail closed production, no arbitrary identity, expiry/rate limits; negative tests |
| 02-003 | Auth/session provider và Guest/DEV UX | FE | 01-004;02-002 | TODO | Guest chỉ chức năng public, DEV test có session thật, expiry/logout/restore, clear cache |
| 02-004 | SuperApp contract stub & integration test doubles | FE+BE | 02-001;02-003 | TODO | Adapter có grant/revoke boundary, không yêu cầu host thực trước khi có; prod readiness ghi blocker riêng |

## Phase 03 — Trang chủ, bản đồ, vị trí

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 03-001 | Spike và chốt map/search/routing provider | FE+BE | 00-003 | TODO | So sánh độ phủ VN, giá/quota, platform support, key restriction; decision record |
| 03-002 | Bản đồ Web/Native + GPS permission/fallback | FE | 03-001;01-003 | TODO | Map thật, marker, current position khi được cấp, denied/manual fallback; web/mobile smoke |
| 03-003 | Địa điểm, geocoding và tìm kiếm | FE+BE | 03-001;01-004 | TODO | Autocomplete debounce, reverse geocode, invalid/empty/error/timeout, key bảo mật; tests |
| 03-004 | Trang chủ map-first và chọn điểm đến | FE | 03-002;03-003 | TODO | Responsive UI, search và map liên kết, accessibility; web/mobile happy path |

## Phase 04 — Điểm đón và tuyến đường

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 04-001 | Chọn/xác nhận điểm đón và điểm đến | FE | 03-004 | TODO | Nhập tay/kéo pin/sửa, validate điểm khác nhau, restore draft |
| 04-002 | Routing provider và typed route contract | FE+BE | 03-001;04-001 | TODO | Polyline/distance/duration authoritative, lỗi no route/rate limit; route tests |
| 04-003 | Hiển thị lộ trình và chỉnh sửa điểm | FE | 04-002 | TODO | Fit map, distance/ETA, edit invalidates stale route/quote; web/mobile smoke |

## Phase 05 — Loại xe và giá dự kiến

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 05-001 | Vehicle service contract và giá cước | BE + phối hợp | 00-004;04-002 | TODO | Mapping Car4 đúng SeatCount=4, Car7 đúng SeatCount=7; test giá trị 5/null bị loại khỏi 2 nhóm, nhóm Bike & fare rules; không sửa enum Driver tùy tiện |
| 05-002 | Quote API authoritative | BE | 05-001 | TODO | quoteId/service/amount/currency/expiration; validation & TTL, regression |
| 05-003 | UI chọn loại xe/quote | FE | 05-002;04-003 | TODO | 3 dịch vụ theo availability, giá/ETA, no service/stale quote/errors |
| 05-004 | Quote integration tests trên DEV | FE+BE | 05-003 | TODO | FE→BE thật, server validates/tampered amount/TTL; Render/Vercel evidence |

## Phase 06 — Đặt xe: xác nhận, thanh toán/ưu đãi

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 06-001 | Trip/booking model và state transition | BE | 00-004;05-002;02-001 | TODO | Migration safe, ownership, state + version; Trip schema/DTO không có DriverSessionId; không thêm bảng nối Trip–Session (D-020) |
| 06-002 | Create/active/detail/cancel API | BE | 06-001 | TODO | Idempotent create; quote expiry; concurrency/authorization; restore active booking |
| 06-003 | Xác nhận booking, phương thức thanh toán/ưu đãi | FE+BE | 05-004;06-001 | TODO | Chốt payment/promo scope; UI không công bố tính năng chưa có; server validation |
| 06-004 | Đặt xe FE và API E2E | FE+BE | 06-002;06-003;02-003 | TODO | Double-click/mất mạng/app resume; pending status; DEV evidence |

## Phase 07 — Tìm và ghép nối tài xế

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 07-001 | Dispatch contract với Driver và gateway | BE + phối hợp | 00-004;06-001 | TODO | Eligibility, location, same DriverProfiles lock, không bảng nối phiên, gateway active trip theo DriverId và aggregate theo thời gian (D-021), shared responsibilities thống nhất; auto-accept ranking D-019 chốt với Driver |
| 07-002 | Dispatch orchestration/idempotent assignment | BE + phối hợp | 07-001;06-002 | TODO | Lock race, accept/reject/timeout, no double assignment; auto-accept: near-tier → completed today ASC → rating DESC → random tie; test và tích hợp Driver |
| 07-003 | Tìm kiếm, không có tài xế, retry/đổi xe/hủy | FE | 07-002;06-004 | TODO | Searching UI, no driver timeout, retry/quote refresh, cancel; không giả thành công |
| 07-004 | Customer ↔ Driver dispatch DEV UAT | FE+BE + phối hợp | 07-003 | TODO | Tài xế test hợp lệ, assign/timeout/cancel, hai phía thống nhất dữ liệu; bằng chứng thực |

## Phase 08 — Theo dõi chuyến và realtime

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 08-001 | Trip event/SignalR hub & authorization | BE | 07-002 | TODO | Customer/group scoped, sequence/version, auth/ownership, no data leak |
| 08-002 | Driver trip status/location wiring | FE+BE + phối hợp | 08-001;07-004 | TODO | Arrived/start/complete do actor hợp lệ; driver position và state theo contract |
| 08-003 | Tracking UI và app resume/reconnect | FE | 08-001;08-002 | TODO | REST snapshot + SignalR, duplicate/out-of-order, mất mạng, không mất active trip |
| 08-004 | Realtime DEV UAT & regression | FE+BE | 08-003 | TODO | Cả customer/driver đúng state, unauthorized isolation, reconnect, tracking smoke |

## Phase 09 — Hoàn thành, thanh toán và đánh giá

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 09-001 | Chốt payment provider/policy | FE+BE | 06-003 | TODO | Phương thức MVP, giá cuối, payment/refund/cancel rules; quyết định owner, credentials DEV nếu cần |
| 09-002 | Payment service/status/idempotency | BE | 09-001;08-002 | TODO | Provider verification theo phương thức; retry/duplicate/fail; payment state độc lập trip |
| 09-003 | Payment UI/receipt/recovery | FE | 09-002;08-003 | TODO | Success/pending/failed/retry được xác thực, hiển thị hóa đơn đúng, restore |
| 09-004 | Rating API/UI và DEV verification | FE+BE | 09-003 | TODO | Owner + completed/unique rating, receipt, payment/rating regression; test thật |

## Phase 10 — Lịch sử, hồ sơ, hỗ trợ

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 10-001 | History/detail/rebook contract và UI | FE+BE | 09-004 | TODO | Paging, ownership, detail, rebook với quote mới, empty/error |
| 10-002 | Customer profile/settings và quyền riêng tư | FE+BE | 02-003;10-001 | TODO | Minimum data, read/update theo scope, permission, logout; không thêm password UI |
| 10-003 | Hỗ trợ/hủy chuyến/feedback và regression | FE+BE | 10-001;10-002 | TODO | Support paths, cancellation details/policy, report bug, privacy UI; DEV tests |

## Phase 11 — UAT, mobile builds và tích hợp

| Task | Công việc | Phạm vi | Phụ thuộc | Status | Acceptance / Evidence |
|---|---|---|---|---|---|
| 11-001 | Full web/backend UAT và security regression | FE+BE | 10-003;08-004;09-004 | TODO | Happy/negative flows, ownership/authorization, duplicate/concurrency, Vercel/Render SHA |
| 11-002 | Android EAS development/preview build & real device | FE | 11-001;01-003 | TODO | Build ID, Android permission/map/notification nếu scope, app resume, smoke & issues |
| 11-003 | iOS EAS development/TestFlight & real device | FE | 11-001;01-003 | TODO | Build ID, iOS permissions, tracking, release checks, smoke & issues |
| 11-004 | Kiểm chứng integration SuperApp + auth production | FE+BE + phối hợp | 02-004;11-001 | TODO | Host contract thật, session exchange, revoke; standalone auth nếu phát hành riêng; BLOCKED khi host/account thiếu |
| 11-005 | Store readiness, báo cáo bàn giao và go/no-go | FE+BE | 11-001;11-002;11-003;11-004 | TODO | Privacy/app signing, policies, test evidence, official approval; không publish production khi chưa được giao |

