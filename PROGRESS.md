# YMo User — Tiến độ dự án

Cập nhật 26/12/2026 (Asia/Ho_Chi_Minh). **29/47 DONE (61,7%); 0 IN_PROGRESS; 2 BLOCKED (hoãn theo D-043); 16 TODO.** Số lượng task, không phải khối lượng/thời gian.

**Checkpoint Phase07 (26/12, hiện hành):** Owner (Tân) xác nhận nhóm đã test xong Phase07, Driver nhận được chuyến và User nhận thông tin tài xế. **07-001–004 DONE theo nghiệm thu core DEV của owner (D-054)**. Source read-only mới nhất: BE dev `3b683a6` (PR#24, có cả các thay đổi Driver ngoài phạm vi Tân) và FE User dev `6b17fbb`; kiểm tra source vẫn chỉ tạo TripAssignment + DriverSessionId khi nhận chuyến thủ công/tự động, màn hình User có thông tin tài xế/xe. PR#18 và #19 fix trước đó đã Live tại BE dev 4cb630c trong kiểm tra 24/12; không coi HEAD mới nhất là SHA thực tế của phiên UAT do owner chưa cung cấp. Prior 103/103 xUnit +36 HTTP và 109 Node/exports fixture chỉ thuộc snapshot đã ghi. Không chạy lại live test, không tuyên bố đã có trace mọi ca biên hoặc xác nhận topology hiện hành. D-053 không còn chặn core Phase07, vẫn cần kiểm soát tại Phase08/11. **Tiếp theo 08-001: Trip event/SignalR hub & authorization.** [Biên bản nghiệm thu do owner xác nhận](reports/2026-12-26-PHASE-07-OWNER-UAT.md).

**Checkpoint Phase07 DEV (24/12, lịch sử trước nghiệm thu):** BE dev bf78df4 (PR#17 Quyền after PR#15, Render dep-dcmavne8bjmc73flu2ng Live) full **Release 0 warning/error, 103/103 xUnit, 36/36 isolated HTTP PASS** on exact detached tree a27539a7, fresh loopback PG/Redis; FE dev b93131e Vercel SUCCESS, 109/109 Node + exports/fixtures prior. D-051 Free Redis ymo-redis-dev available/private, linked DEV; state200 enabled=true/no offer/trip. Owner confirmed actual seeded demo Driver + Google Routes scoped approval (D-052). Initial current session HTTP200 Closing (isOnline=false, pending authoritative trip summary); recheck HTTP200 Active (isOnline=true, ended=false, no pending reason); no session/face/location writes by agent; heartbeat90s, sweep15s. Single guest live TWO_WHEELER quote from public Tôn Đức Thắng University to Crescent Mall HTTP200, 2,872m/530s, polyline present, DB fare 17,232 VND; no actual pickup matrix/booking yet. Customer dispatch gate absent/default false; owner cho phép UAT tạm; **new topology blocker**: Owner xác nhận two DEV Render backends cùng PostgreSQL khác Redis; Driver phone points ymo-be-quyen.onrender.com, User previously verified ymo-be-devt.onrender.com. Both health/rates200, guest dispatch401; GitHub dev and Quyen trees identical, remote Quyen deployed SHA unknown. Driver heartbeat and DEV Customer session are process-local; even shared DB/Redis does not make dual monitors safe. Need owner choose one integration backend and isolate/temporarily pause competing service on shared DB before controlled gate/account, actual two-client UAT and cleanup. 07-001–004 remain BLOCKED at acceptance; total 25/47 DONE. [Báo cáo DEV UAT](reports/2026-12-24-PHASE-07-DEV-UAT.md).

**Checkpoint Phase06 (24/12, đã hoàn thành):** 06-001–004 DONE theo core DEV D-043/D-048. BE PR#14 dev/Tan bb51c89; verified additive migration and cash-only customer booking in existing Trip/Fare, owner-bound quotes, transaction lock, pending-dispatch state isolated from Driver matching. PostgreSQL16 HTTP 36 PASS, fare DB 13 PASS, quote73/route83/places102 PASS. FE dev84e107e test-only successor of ef7f9e69 (Vercel live application), 107/107 Node, lint/typecheck, Web/Android/iOS exports, six guest booking layouts + mobile authenticated lost-response recovery PASS. Real Render test 11/11; public route 930m, ô tô 4 chỗ 28.000đ correct minimum, create pending/cancel/version/active/idempotent passed. Real Vercel UI signed-in quote→confirm→pending→cancel→logout passed. Two controlled DEV test trips cancelled, no payment or driver assignment; original DEV account unchanged. No production rollout. 25/47 overall, Phase07 next (Customer–Driver contract first). [Báo cáo Phase06](reports/2026-12-24-PHASE-06.md).

**Checkpoint Phase05 — bảng giá v2 (24/12, giá hiện hành; tiến độ lịch sử):** Owner duyệt agent điều chỉnh D-047. Bike 6k/5.5k/5k; Car4 14k/12k/10k; Car7 16k/14k/12k theo 0–5/5–15/>15km; min billable 2km (12k/28k/32k). BE PR#13 dev/Tan67e5b6a, migration chỉ FareRateTiers; isolated PostgreSQL16 12 checks PASS, Release0 warn/error, quote73 + Places102 + Routes83 PASS. Render rates actual HTTP200 source=database 9 rows; explicit DEV initializer tắt false, redeploy Live và verify lại đủ 9 rows. FE devdc1eb9f Vercel SUCCESS, 105/105 Node, lint/typecheck, Web/Android/iOS exports, 5 route widths +6 booking layouts PASS. Public actual 20,9 km/41 phút: Car4 249.150đ, Car7 290.980đ, chuyển xe đúng giá; chưa tạo Trip/payment. Production rollout riêng, no Driver enum/workflow/key/Billing/main/Quyen change. Phase05 remains 4/4 DONE, 21/47 overall; tiếp Phase06. [Báo cáo v2](reports/2026-12-24-FARE-TARIFF-V2.md).

**Checkpoint Phase05 (24/12, lịch sử trước điều chỉnh):** 05-001–004 DONE (4/4, core DEV). D-045 bảng giá owner, tính lũy tiến theo phần km, Car4/Car7 cùng cước; D-046 quote BE bảo vệ TTL 5 phút, UI không giá mẫu, 1 mode/lần, lỗi/hết hạn disable confirm. BE PR#12 dev/Tan fdaa3a6; Release0 warnings/errors, 63 quote + 185 regression checks PASS. Render actual rates exact approved-dev-default (active DB tariff rỗng ở DEV, cần cấu hình trước production), TWO_WHEELER 1281m/401s/6.405đ. FE dev2895949 Vercel SUCCESS; 105/105 Node, lint/typecheck, Web/Android/iOS exports PASS; quote 5 widths gồm expiry, Places5, booking6 PASS. Public Web actual 20,9 km/41 phút, Car4/7 286.895đ, Google Embed; không click đặt xe cuối. Không đổi DB, Driver, key/Billing; vẫn hoãn 2 gate D-043, không signed-device UAT. **Tiếp theo Phase06: Trip/booking + xác nhận có quote hợp lệ**, chưa tạo Trip/thanh toán. [Báo cáo Phase05](reports/2026-12-24-PHASE-05.md).

**Checkpoint Phase04 (24/12, lịch sử):** D-043 Tân duyệt hoãn Maps JS/reverse/native của Phase03, không chặn core. 03-004 DONE theo core acceptance; 03-002/003 BLOCKED hoãn. **Phase04 3/3 DONE theo phạm vi core đã duyệt.** BE PR#11 dev/Tan e6be7e5 deployed (actual endpoint 400 invalid, 200 TWO_WHEELER 1281m/401s + actual geometry); FE devbdacd0b Vercel SUCCESS, 101/101 node/lint/typecheck/Web+Android+iOS export PASS, Embed/SDK route fixtures 10 cases, Places5/booking6 PASS. Actual public FPT/Tôn Đức Thắng→booking selected coordinates + Google Embed, DRIVE **20,8 km / 41 phút**, đổi Car4→Car7 giữ route, không có console error hoặc tạo Trip. Native signed-device/real SDK chưa nghiệm thu, D-043 trước release. Không đổi Driver, DB, key, Billing. Tiếp theo Phase05: giá cước và quote authoritative ([report](reports/2026-12-24-PHASE-04.md)). Các checkpoint dưới là lịch sử.


**Checkpoint 24/12 — Phase 03:** FE `dev7b82d69` Vercel SUCCESS (5e3tgHRD1RvSBU8vzmp5H4FKu9K1). Code hoàn thiện picker riêng khỏi Embed, Home 2 nút ghim 44px, reverse tọa độ/fallback, đồng bộ selected stops, GPS và popup. 97/97 Node, lint/typecheck/Web + Android/iOS bundle exports, 5-width location fixture, 17-width responsive + 4 failure scenarios PASS. Public live FPT/Tôn Đức Thắng autocomplete/details → booking → Google Embed route PASS; live SDK picker Permission Denied (fallback nhập tay PASS), reverse HTTP503/Render BILLING_REQUIRED. Native signed-device UAT chưa có. **03-002 và 03-003 BLOCKED; 03-004 IN_PROGRESS; 03-001 DONE.** Không đổi BE, Driver, key hoặc Billing. Nghiệm thu còn thiếu đúng Google Maps JS Web, Geocoding backend và device Android/iOS. [Báo cáo & bằng chứng](reports/2026-12-24-PHASE-03.md). Các checkpoint cũ bên dưới là lịch sử.


**Checkpoint 23/12 — popup & key chính chủ (lịch sử):** FE deve7199f0/Vercel SUCCESS (BDUadMirCjBWksGb7Fx2vJrHJKBp); popup nổi dưới ô 6px, không đổi geometry pickup/destination/submit; fixture320/360/768/1024/1440, 95/95 node, lint/typecheck/Web export PASS. Public live Google 5 gợi ý FPT + 5 Tôn Đức Thắng, details và /booking selected stops PASS. D-042: Render Live với key YMo-Backend-Dev qua Dispatch__GoogleRoutesApiKey, bỏ CustomerPlaces__ApiKey override; Vercel đã đổi key Web/Android/iOS chính chủ, Web restriction exact Vercel/localhost. Live iframe dùng đúng key Web mới nhưng Google từ chối vì Maps Embed API chưa kích hoạt, Cloud đòi cấu hình Maps Billing riêng (India); không đổi Billing. Native signed device và live reverse chưa kiểm chứng; tổng 13/47 DONE, 03-003 IN_PROGRESS, 03-002 BLOCKED. Hướng dẫn rotation tại FE docs/GOOGLE-MAPS-CONFIG.md; không đổi source/triển khai Driver.

**Checkpoint trước 03-003 (23/12):** FE dev2a5fe36/Vercel SUCCESS. Bản tìm theo từng ký tự (2+, debounce 300ms), GPS 1 chạm trực tiếp không reverse;95/95 node tests + lint/typecheck/web export + browser fixture320/768/1440 PASS. D-041: owner duyệt key backend 3 API, Render CustomerPlaces__ApiKey override riêng (không đổi Dispatch/Driver), re-deploy Live. Public Vercel tìm “Đại học F” → “Đại học FPT Hồ Chí Minh”, chọn FPT/Tôn Đức Thắng ở 2 ô và /booking selected stops PASS với API thật. Live reverse/map-pin và native device UAT chưa thực hiện, 03-003 IN_PROGRESS, 13/47 DONE. Bằng chứng WORK-LOG; checkpoint trước bên dưới là lịch sử.

FE Home hiện đã push và phát hành **dev0e6e1e6**, Vercel3bEVEU9Uarkb6gn2nUn3DVvPhC7n Ready/Current.30 local checks và kiểm tra trực tiếp public5 widths PASS; API thật vẫn503, UX lỗi/GPS tọa độ mô phỏng/nhập tay→booking PASS. Không mock hoặc Google-success claim. [Báo cáo phát hành](reports/2026-12-23-FE-HOME-PUBLICATION.md).

Hiện tại **03-003: Places đã bật trên Render theo duyệt mới**. BE dev85bd98f Live,102 Places/privacy +71 auth checks PASS. Đã bỏ override key Customer do agent tạo, dùng đúng Dispatch key owner vừa thêm; kiểm tra mới dep-dclms8flot8c73fr7rq0 xác nhận cùng Billing requirement. Gọi Google từ Render xác nhận Geocoding BILLING_REQUIRED và autocomplete403 chưa phân loại; lookup client trả503 an toàn. FE5c15fb7 Vercel Ready,27 tests và Web/iOS/Android export PASS. Chưa Google live acceptance; không thay Billing/key restrictions. [Bằng chứng](reports/2026-12-23-PLACES-SEARCH.md).

Hiện tại **Google Maps đã lên Vercel DEV /booking** bằng Share/Embed chính thức (D-036). Commit01ea0a2 / deployment3xpxoFoi1EmeR6UtLfQNeqrbKCVm success; local và public real browser map/Google attribution/5 widths/manual edit PASS. Key/Driver/native SDK giữ nguyên, không audit account.13/47 DONE;03-002 chưa DONE vì app point/GPS/route và native UAT còn thiếu. [Mở bản đồ](https://ymo-fe-user.vercel.app/booking), [bằng chứng](reports/2026-12-23-GOOGLE-MAPS-evidence.json).

| Phase | Nội dung | DONE/tổng | Status |
|---|---|---:|---|
| 00 | Khởi tạo quản trị dự án | 4/4 | DONE |
| 01 | Nền tảng FE universal | 4/4 | DONE |
| 02 | Customer session & SuperApp adapter | 4/4 | DONE |
| 03 | Trang chủ, bản đồ, vị trí | 2/4 | BLOCKED (hoãn 2 gate, core accepted D-043) |
| 04 | Điểm đón và tuyến đường | 3/3 | DONE (core scoped D-043) |
| 05 | Loại xe và giá dự kiến | 4/4 | DONE (core DEV) |
| 06 | Đặt xe: xác nhận, thanh toán/ưu đãi | 4/4 | DONE (core DEV D-043/D-048) |
| 07 | Tìm và ghép nối tài xế | 4/4 | DONE (core DEV; owner UAT 26/12, D-054) |
| 08 | Theo dõi chuyến và realtime | 0/4 | TODO |
| 09 | Hoàn thành, thanh toán và đánh giá | 0/4 | TODO |
| 10 | Lịch sử, hồ sơ, hỗ trợ | 0/3 | TODO |
| 11 | UAT, mobile builds và tích hợp | 0/5 | TODO |

## Quyết định và bằng chứng (các checkpoint bên dưới là lịch sử)

- [Alignment hiện hành](docs/06-USER-DRIVER-ALIGNMENT.md): giữ Motorcycle/Car4=4/Car7=7 danh nghĩa; D-049 bỏ cấm liên kết Trip–Session, reuse TripAssignment.DriverSessionId hiện có khi cần; toàn bộ Driver/session/statistics/activity/income do Quyền. Dispatch dùng assignment/phiên và tự đếm daily Completed cho ranking. D-022 supersede đề xuất aggregate phiên; không sửa code/shared BE của Quyền.
- [00-003 DEV](reports/2026-12-22-DEV-BASELINE.md): FE fce68b7 đã Vercel success đúng dev/SHA; root/deep link/assets/browser smoke PASS, Render health 200, BE build PASS.
- [01-001 foundation](reports/2026-12-22-FE-FOUNDATION.md): lint/typecheck, 4 HTTP tests, SDK check PASS; Android/iOS export đều PASS, có Hermes bundle + metadata. Kế hoạch native và runner tại YMo-FE-User/docs/FOUNDATION.md. Không claim APK/IPA/install/device UAT.
- Source snapshot mới nhất sau fetch: workspace main 2229d1e (đã giữ đủ local runtime logs), BE Tan/dev42b7042, Quyen cd410e2 ở kiểm tra cuối (rating default/migration mới, không merge), FE dev da49b7c (phần FE 01-004 đã Vercel Ready đúng SHA). BE Customer module đã merge, shared Program chỉ thêm một dòng đã duyệt; bin/obj phát sinh build giữ unstaged, Driver source không đổi. FE giữ nguyên da49b7c.

- [01-002 brand/layout](reports/2026-12-22-BRAND-FOUNDATION.md): logo gốc, shared tokens/components, responsive 5 kích thước, keyboard/light-dark; 7 tests + lint/typecheck/web/native exports PASS; Lighthouse accessibility/best-practices/SEO 100. FE dev d11e3f1, Vercel Ready, HTTP/browser smoke PASS. Native device/icon-mask UAT để Phase 11.

- [01-003 platform/navigation](reports/2026-12-22-NAVIGATION-FOUNDATION.md): shared routes + native/web splash boundary; 7 HTTP + 3 contrast/logo tests, lint/typecheck, Web/Android/iOS exports PASS; browser direct links/query/current tab/keyboard/history/404 recovery. Vercel dev/fd2ef7a Ready; live HTTP/browser PASS. OS native linking chưa UAT, thuộc Phase 11.

- [01-004 API foundation](reports/2026-12-22-API-FOUNDATION.md): env, required decoder, typed errors, tổng deadline/hủy, retry GET, cache public theo instance;26 API +7 SSR +3 design tests PASS; lint/typecheck, app exports và riêng API Hermes compile PASS. Node shared client -> Render healthy; browser harness ánh xạ CORS thành network. Vercel dev/da49b7c Ready, HTTP/browser regression PASS; cấu hình đã được duyệt/áp dụng và task DONE sau kiểm chứng redeploy.

## Phụ thuộc còn lại theo Phase

- 01-004 đã gỡ blocker: Render key5 exact FE origin, keys1–4 giữ nguyên; CORS/preflight/auth/negative-origin PASS. Vercel EXPO_PUBLIC_API_BASE_URL đã lưu, environment tracks dev dù mang nhãn Production; MFA hoàn tất trực tiếp, redeploy HLh3fd8w2YwuJ4YDkpdc38uCx8pA Ready đúng da49b7c và smoke PASS.
- 07: DONE core DEV theo D-054. Nhóm đã nghiệm thu nhận chuyến và hiển thị thông tin tài xế phía User. PR#18 bỏ heartbeat expiry; PR#19 bỏ gate dispatch riêng của Customer booking (vẫn kiểm tra global Dispatch.Enabled); lịch sử PendingDispatch không tự replay. Hai backend/Redis, exact UAT SHA, ca biên live chưa được đối chiếu độc lập; theo dõi Phase08/11, không chặn bước kế.
- 08 (tiếp theo): 08-001 Trip event/SignalR hub & authorization; đối chiếu code Driver đã có, location/hub/payload/frequency/privacy và reconnect theo phạm vi đã chốt; không thay quy trình phiên/thống kê Driver.
- D-013/Phase 11: identifiers/account/signing/device access và native builds thực tế; không chặn nền tảng UI.
- Provider/fare/payment/production host auth cần quyết định đúng Phase; npm audit 12 high + 2 moderate cần triage tương thích trước release.

## Git và giới hạn

FE trên dev, BE trên Tan, workspace trên main. Không thay code Driver/Quyen; shared Program.cs chỉ thêm Customer registration đã được owner duyệt. Không tạo native project/sign/publish store, không thay dashboard settings trong02-001. Tài liệu workspace đang local. FE đã commit/push dev da49b7c theo quyền được cấp; Vercel đã Ready đúng SHA; public HTTP/browser smoke PASS. Nhánh dev/Tan là nhánh lâu dài, không xóa.

Nguồn: [ROADMAP](planning/ROADMAP.md), [WORK-LOG](WORK-LOG.md), [DECISIONS](DECISIONS.md). Checkpoint nền tảng trước đây: còn 38 task chưa DONE; chưa có Customer E2E/native device evidence. Xem tổng hiện hành đầu tài liệu.




[02-001 evidence](reports/2026-12-22-CUSTOMER-IDENTITY.md): [PR#1](https://github.com/YSuperApp/YMo-BE/pull/1) merged42b7042, Render Live dep-dcl2ldgn74is73cm2aeg;34 local checks và7 deployed checks PASS. Mapping hiện là owner key issuer+subject, không claim persisted Customer profile/local ID.02-002 đã triển khai/deploy nhưng BLOCKED ở nhập cấu hình DEV;02-004 host integration vẫn TODO.

02-002 BLOCKED at runtime activation: PR#4 merged dev/Tan3d6252a after fresh dev check preserving Quyen PR#3. Render Live exact SHA;71 local and6 deployed default-off checks PASS. Owner approved configuration; browser upload path restriction prevents import. No Customer vars saved; operator import needed before positive login/logout verification. No Driver source/DB/migration edits.

- 02-002 latest checkpoint: [PR#4](https://github.com/YSuperApp/YMo-BE/pull/4) merged3d6252a; Render Live dep-dcl3ce49v7es739tqqv0. [Evidence/blocker and operator step](reports/2026-12-22-DEV-CUSTOMER-SESSION.md). No missing approval; import tool rejects local file path.

-02-003 BLOCKED after implementation on FE dev e5567c7 (clean):51 tests/lint/typecheck/Web+native exports PASS. Vercel Ready DHehmR7PWJPqJPEny4SUV8WSQTs1 exact SHA;10 public HTTP checks and browser Guest/no-DEV-form/clean console PASS. Positive Render auth waits02-002 import; responsive evidence pending. Inherited audit findings tracked11-001 (review29/12/2026). [Evidence](reports/2026-12-22-FE-CUSTOMER-SESSION.md).

- Current checkpoint supersedes earlier configuration blockers: Render dep-dcl3qqvlk1mc73f415pg Live,02-002 DONE,02-003 IN_PROGRESS.10/47 DONE,1 IN_PROGRESS,0 BLOCKED,36 TODO. [BE enabled evidence](reports/2026-12-22-DEV-CUSTOMER-SESSION-enabled-smoke.json), [FE real API evidence](reports/2026-12-22-FE-CUSTOMER-SESSION-real-api.json).

- Current final checkpoint:02-003 DONE at FE dev b38d474/Vercel A9gHZeJ573FBAEtVxoykL9WKFChp,51 local +25 real browser +10 final HTTP checks.11/47 DONE,0 IN_PROGRESS,0 BLOCKED,36 TODO. [Final evidence](reports/2026-12-22-FE-CUSTOMER-SESSION.md). Earlier pending runtime/UI checkpoints are historical; inherited toolchain audit and native real-device UAT remain11-001/Phase11.

- Current checkpoint:02-004 DONE at cc2f09b, Phase02 complete. BE review4a06966 captured in [reuse inventory](reports/2026-12-22-BE-MERGE-REUSE.md); coordinate DriverSessionId/SeatCount/status/quote gaps in later phases, avoid duplicate Trip/Dispatch work. [Adapter evidence](reports/2026-12-22-SUPERAPP-ADAPTER.md).

- Current checkpoint03-001: nghiên cứu provider hoàn tất, BLOCKED ở D-009 (chốt provider/ngân sách/quota). Google được đề xuất có điều kiện; TWO_WHEELER Enterprise và matrix theo phần tử đã đối chiếu. [So sánh và phương án duyệt](reports/2026-12-22-MAP-PROVIDER-SPIKE.md). BE dev sau fetch4a06966; FE36f9a5f có concurrent UI/package edits giữ nguyên. Chưa gọi API có key/billing, chưa kiểm chứng native.12/47 DONE,0 IN_PROGRESS,1 BLOCKED,34 TODO.03-002/03-003 phụ thuộc03-001; chuẩn bị boundary/verification trong report, chưa install vào package đang sửa.

-23/12 checkpoint03-001 supersedes budget pending: Tân ưu tiên thử miễn phí (D-031); đánh giá VIETMAP Trial trước, không billing/top-up/upgrade. Docs xác nhận Tile mặc định Off, nên cần tài khoản dự án xác minh quyền map/quota trước khi chốt D-009. BE Google ETA Driver giữ nguyên; FE dev332fb63/UI giữ nguyên.12/47 DONE;0 IN_PROGRESS;1 BLOCKED;34 TODO. [Kết quả và bước tạo Trial](reports/2026-12-22-MAP-PROVIDER-SPIKE.md). Chưa gọi API thực hoặc nghiệm thu map/native.

-23/12 account inspected: Trial60.000 transactions chưa dùng; quota thực1.500/ngày (khác docs public),Tile Off. BE Tan thêm standalone trial smoke, offline/syntax PASS, key template riêng được Git bỏ qua. Chờ chủ tài khoản lưu Services key để chạy tối đa3 Trial calls; chưa live/map/native PASS. [Account evidence](reports/2026-12-23-VIETMAP-TRIAL-evidence.json).12/47 DONE,0 IN_PROGRESS,1 BLOCKED,34 TODO; FE332fb63 không đổi.

-23/12 live checkpoint supersedes Services provisioning blocker: owner saved key;3 Trial service requests PASS, quoted config parser fixed + regression PASS; no retry/paid call/upgrade. Tile Off/native verification remain03-001 blockers.12/47 DONE,0 IN_PROGRESS,1 BLOCKED,34 TODO. No FE/Driver/shared config/deploy changes.

-23/12 provider switch supersedes all VIETMAP follow-ups above: Google Maps selected by owner; VIETMAP local smoke/key removed, old evidence kept as historical only. Private ignored Google Demo Key template prepared; credentials/eligibility and platform tests pending.12/47 DONE,0 IN_PROGRESS,1 BLOCKED,34 TODO.

-23/12 Google Cloud configuration checkpoint: standard platform keys replace prior Demo Key plan. BE key name confirmed Dispatch__GoogleRoutesApiKey; no secret values read into outputs. FE private template/native config ready, app.json owner edits and .claude/settings.json deletion retained. Config/typecheck/lint/web export PASS; no Cloud/Render/Vercel changes or paid Google calls.12/47 DONE,0 IN_PROGRESS,1 BLOCKED,34 TODO.

-23/12 latest checkpoint supersedes earlier provider/key blockers:03-001 DONE (spike/selection),03-002 BLOCKED (real Billing/native gate).13/47 DONE,0 IN_PROGRESS,1 BLOCKED,33 TODO. Local FE cf46a1b saved, not pushed/deployed; owner app.json/.claude edits preserved.03-003 can begin independent contracts after completed03-001; live Places still needs correct API scope/project readiness.

- Retry theo yêu cầu owner: Google vẫn Permission Denied; probe độc lập dùng key hiện tại từ file, cùng localhost origin xác nhận auth-failure, không phải chỉ cache Metro. Có blocker mới từ UI đang sửa: /booking500 do thiếu assets/home/hero-wave.svg; source/asset owner giữ nguyên.03-002 vẫn BLOCKED,13/47 DONE; không đổi Billing/quota/deploy. [Retry evidence](reports/2026-12-23-GOOGLE-MAPS-evidence.json).

- Latest key-change retry: key Web hiện tại đọc trực tiếp từ FE.env.local vẫn nhận Google gm_authFailure / Permission Denied trong1 SDK request độc lập, không qua Metro cache.03-002 vẫn BLOCKED;13/47 DONE. Không đổi Cloud/Billing/quota/deploy hoặc chạy lại test không liên quan.

- Confirmed root cause supersedes earlier Billing uncertainty: account linked but CLOSED, reopen disabled; no payment detail/account number accessed or changes made. Hydration warning from owner log not reproduced in fresh localhost8081 or current user-tab console; no source changes or fix claim.13/47 DONE,03-002 BLOCKED.

- Owner clarification supersedes prior CLOSED-account causal claim: replacement key belongs to another person, setup approved and Driver works per owner. No further account/Billing/permission audits; do not require reopening YMo-Demo-Map on this basis. Current Web cause unconfirmed;13/47 DONE,03-002 BLOCKED.

- Current visible-map checkpoint: actual Google Embed view works on localhost8081;01ea0a2 pushed dev, deployment pending.13/47 DONE,03-002 partial/SDK-native acceptance still BLOCKED. No key/Billing modifications; other-window Home/font work preserved.

- Visible-map deployment closure:01ea0a2 Vercel success, actual Google Embed on public /booking PASS with no runtime errors. User visible-map goal fulfilled; full03-002 API/native requirements remain open,13/47 DONE. No account/key changes or Driver source edits.

- 2026-12-23 requested Geocoding retry: existing BE key, one bounded public-address call; HTTP 200 but provider REQUEST_DENIED, zero results/coordinates/address. Sanitized classification SERVICE_OR_ORIGIN_NOT_ALLOWED is not a confirmed account/Billing root cause. Reverse skipped after denial. No key output, Cloud setting change, or live acceptance claim. Task03-003 remains IN_PROGRESS;13/47 DONE.

- 03-003 DEV closure: Vercel5jBQMihWKKAjV6qwEQYxwz9Xapiv Ready/Current đúng5c15fb7. Actual public app + Render disabled503/CORS + synthetic-browser GPS confirmation PASS at390/1440,0 runtime errors. Google lookup/native device acceptance remain unverified;13/47 DONE,03-003 IN_PROGRESS.

- Chẩn đoán theo câu hỏi owner lúc2026-12-23T05:17:52Z: một reverse Geocoding request từ Windows local trả REQUEST_DENIED, thông báo Google “This IP, site or mobile application is not authorized to use this API key”; nguồn gọi hiện tại không được key cho phép. Phản hồi ghi request IP và empty referer; bằng chứng đã che IP/key. Chưa xác định loại restriction cụ thể (IP/site/mobile), chưa kiểm thử provider từ Render do CustomerPlaces vẫn OFF theo duyệt. Không suy ra Driver lỗi hoặc Billing lỗi. Phân biệt local-origin denial với Render disabled503. Không thay key/restrictions/account hay bật module. Evidence reports/evidence/03-003/geocoding-denial-detail.json.

- 23/12 owner yêu cầu bật Places trên Render, supersedes trạng thái OFF của D-037. Render Free không hỗ trợ Shell. Thêm CustomerPlaces__Enabled=true và CustomerPlaces__ApiKey dùng lại key BE.env đã được duyệt, không sửa key/config Driver; giữ guard60/phút và200/ngày mỗi tiến trình. Deployment dep-dclm4luc6qcc73dpuieg Live. Hai yêu cầu qua Render thật (reverse/autocomplete) vẫn503 PLACES_UNAVAILABLE; chưa kết luận Google reason từ503. Evidence render-enabled-places.json. Bổ sung log nội bộ enum an toàn,102 checks/Release0 warnings PASS; PR9 đang review/merge, không thay public error hay limits.

## Render enabled — nguyên nhân provider đã xác minh

Owner đã yêu cầu bật Places. Đã thêm CustomerPlaces__Enabled=true và CustomerPlaces__ApiKey tái sử dụng key BE được phép, giữ giới hạn60/phút,200/ngày mỗi tiến trình và không đổi Driver. Cấu hình deploy dep-dclm4luc6qcc73dpuieg Live.

PR #9 https://github.com/YSuperApp/YMo-BE/pull/9 đã merge dev85bd98f; Render dep-dclm72dbedkc73a9skvg Live đúng SHA.102 Places/log-privacy checks +71 auth regression PASS, Release0 warnings/errors. Log chỉ operation/category/status whitelist, không provider message/metadata/key/IP/URL/tọa độ/địa chỉ.

Gọi từ Render thật xác nhận Geocoding: BILLING_REQUIRED, upstream HTTP200; autocomplete: UPSTREAM_REJECTED, upstream HTTP403 (chưa xác định chi tiết). Cả hai API client vẫn nhận503 PLACES_UNAVAILABLE theo hợp đồng. Đây là bằng chứng Billing requirement của Geocoding trên project key đang dùng, không phải khẳng định tài khoản nào CLOSED hoặc kết luận Places403 cùng nguyên nhân. Không audit Google account, không bật Billing/thanh toán/upgrade, không đổi key/restrictions. Places giữ ON theo yêu cầu mới. Tổng4 Google requests trong lần bật và chẩn đoán, không retry.

Bằng chứng: reports/evidence/03-003/render-enabled-diagnosis.json và render-diagnostic-places.json.03-003 vẫn IN_PROGRESS;13/47 DONE. Cần chủ key xử lý Billing của đúng project trước khi nghiệm thu lookup thật, đồng thời xác minh riêng quyền Places API(New) nếu403 còn tồn tại.

## Xác minh lại đúng key Dispatch của owner

Owner lưu ý Dispatch__GoogleRoutesApiKey chưa có trên Render trong lần kiểm tra trước. Agent đã dùng CustomerPlaces__ApiKey sao chép từ BE.env, chưa giải thích đủ rõ thứ tự ưu tiên. Đã nhận thiếu sót này; kết quả cũ không tự áp dụng cho biến Dispatch mới.

Đã xóa riêng CustomerPlaces__ApiKey do agent tạo, giữ CustomerPlaces__Enabled=true, không sửa biến Dispatch__GoogleRoutesApiKey do owner vừa thêm. Render dep-dclms8flot8c73fr7rq0 Live, source85bd98f. Kiểm tra tên biến trên dashboard xác nhận Dispatch hiện diện, Customer override vắng mặt; không đọc/xuất giá trị key Render. Places dùng fallback Dispatch theo Helpers/CustomerPlaces.cs.

Hai request mới lúc2026-12-23T06:48:10Z từ Render: reverse client503/upstream200 Category=BILLING_REQUIRED; autocomplete client503/upstream403 Category=UPSTREAM_REJECTED. Đây mới là bằng chứng áp dụng cho Dispatch key của owner trên Render. Cần chủ key xử lý Billing của đúng project; không kết luận tài khoản nào CLOSED hoặc Places403 cùng nguyên nhân. Giữ enabled theo owner, không đổi Google/Billing/restrictions/limits, không retry. Evidence reports/evidence/03-003/render-dispatch-diagnosis.json và render-dispatch-key.json.13/47 DONE,03-003 IN_PROGRESS.

- Retry theo yêu cầu owner lúc 2026-12-23T07:13:55.925Z: gọi qua Render hiện tại, reverse và autocomplete đều503 PLACES_UNAVAILABLE, không có địa chỉ/tọa độ/gợi ý. Log runtime mới nhất vẫn reverse BILLING_REQUIRED/upstream200 và autocomplete UPSTREAM_REJECTED/upstream403. Không đổi cấu hình/key/Billing, không retry tự động; không kiểm tra deployment SHA trong lượt endpoint-only này. Evidence reports/evidence/03-003/render-retry-2026-12-23T07-13-55-912Z.json.13/47 DONE;03-003 IN_PROGRESS.

- Public map closure0e6e1e6: actual Google Share/Embed tiles + attribution/Terms PASS after load; evidence reports/evidence/03-003/home-publication/live-google-map.json. Lookup503 remains separate; no claim programmatic pins or route accepted.
