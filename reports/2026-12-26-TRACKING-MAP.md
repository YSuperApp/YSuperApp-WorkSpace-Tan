# 26/12/2026 — Hoàn thiện giao diện theo dõi tài xế đến điểm đón

**Phạm vi:** FE User, follow-up Phase 08 / 03-002 và Phase 11; giữ nguyên nghiệm thu core Phase 08 của owner, không mở lại các task đã DONE. Owner muốn màn hình khi Driver nhận chuyến và di chuyển tới điểm đón trước khi tiếp tục Phase 09. Owner duyệt OpenStreetMap/Leaflet chỉ cho tracking Web DEV (D-058). Không sửa BE, Driver, dữ liệu, pricing, Google key, Billing hay cấu hình môi trường.

## Thay đổi

- Heading assigned rõ ràng; khung theo dõi đứng trước thông tin tài xế. Assigned/arrived theo GPS tài xế và điểm đón; in-progress chuyển camera sang điểm đến. Cả hai marker, auto-fit camera khi có GPS mới trên Google SDK và native; drag ngừng bám, nút theo dõi lại. Không tái tạo marker Web mỗi mẫu GPS.
- Khoảng cách đường thẳng (không phải quãng đường chạy xe/ETA); trạng thái GPS mới, đã hết hạn hoặc đang chờ, ẩn driver marker khi không còn tươi. Không gia hạn TTL khi nhận snapshot trùng. Không hiển thị tracking sau trạng thái terminal.
- Embed Web vẫn là cấu hình booking DEV hiện hành. Theo owner duyệt, nút Xem vị trí tài xế mở modal OpenStreetMap (Leaflet 1.9.4) chỉ chứa GPS gốc của tài xế; không truyền/hiển thị điểm đón, điểm đến, địa chỉ, route, polyline Google trên OSM. Tile public standard HTTPS XYZ, attribution hiển thị, keepBuffer 0, updateWhenIdle, không prefetch, browser cache mặc định, strict-origin referrer policy; chỉ mount khi mở modal và GPS tươi, unmount khi đóng/hết hạn/terminal. Không production provider/SLA; chỉ allow host ymo-fe-user.vercel.app hoặc localhost/127.0.0.1 với đúng API devt origin và Embed; kill switch EXPO_PUBLIC_TRACKING_OSM_MODE=off hoặc dùng SDK. Google SDK giữ opt-in sẵn có. Không đổi Google/Billing.
- Không tạo route tài xế → điểm đón/ETA giả. Không tuyên bố native đã cài được hay signed-device/paired live GPS UAT đã PASS.

## Kiểm chứng

- FE base dev 3ea50291d948ecdcfe10a721602cafdf3b03cebe; tree mới a83a3ec19b3a9deb574f8562ae280aa125dae411, commit 9fa0b90fcf5ab7dd1e8d404ff0203f7ccd192db1 (Vercel SUCCESS); sau owner approve, commit 0b78f0f797f8c3f3b469304728ba66b87482b747 tree a546487f9d1cba18d929f37f9e71ff663259b27e. Hai lần update dev fast-forward có lease, connector xác nhận exact HEAD.
- npm run lint / npm run typecheck PASS; node --test tests/*.test.cjs 120/120 PASS (cả Web SDK và Embed export).
- Expo export Web SDK/Embed, Android, iOS max-workers 2 PASS. Fixture env giả, không key thật.
- Playwright browser customer-dispatch-browser.cjs: SDK và Embed PASS: tìm xe, unmatched/retry với quote mới, driver summary, GPS mới, arrived, stale trip version, cancel. SDK kiểm tra vị trí marker, camera điểm đón, drag/manual follow, ẩn GPS quá hạn; Embed kiểm tra thông báo giới hạn và không tải SDK tracking. Google SDK/API được intercept, tọa độ/tài xế hoàn toàn giả; không chạy trip/driver UAT thật.
- Native bundle không thay thế signed build/device UAT. Browser harness cần phục vụ dist/client assets + SSR và cùng EXPO_PUBLIC_* cho server/client. Lần đầu fixture không hydrate vì thiếu asset serving; một lần fixture cancel trả tracking terminal không đúng contract, đã sửa fixture, chạy lại đạt.
- OSM follow-up: lint/typecheck PASS, 121/121 Node PASS, Web/Android/iOS export PASS; Leaflet CSS adaptation giữ BSD-2-Clause license, bỏ 4 URL declarations không dùng do Metro không hỗ trợ local CSS URLs. Browser OSM fixture PASS: no tile before modal open, XYZ only, attribution, persistent marker move, expiry remove map, close, cancel; test data/API/tiles intercepted, zero live traffic. Native resolves stub. Web Embed kill-switch off export + browser regression PASS, 0 OSM requests.
- Vercel 0b78f0f: SUCCESS exact SHA /booking HTTP200

## Task status

35/47 DONE, 1 IN_PROGRESS (09-003), 2 BLOCKED (03-002/003), 9 TODO. Giữ D-043/D-053 và 11 signed-device/full-provider/UAT; OSM tracking Web DEV đã có implementation; 03-002 vẫn BLOCKED vì full Google SDK authorization/native signed UAT chưa được xác nhận; OSM actual tiles và paired live Driver GPS vẫn cần nghiệm thu. 09-003 tiếp tục paired UAT hóa đơn tiền mặt; 09-004 rating chỉ cho owner chuyến completed, một lần/chuyến, cần phối hợp Quyền về aggregate.
