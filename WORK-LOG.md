# WORK LOG — YMo User

Ghi nối tiếp theo ngày/phiên (Asia/Ho_Chi_Minh); không xóa historical facts. Không ghi tokens, secrets, địa chỉ/PII thật.

## 22/12/2026 — Workspace foundation
- Task: 00-001, 00-002.
- Đã đọc repository GitHub: YMo-FE-User dev (fd6f6b2bb587), YMo-BE dev/Tan (1cd571419398), Quyen (ef2462638281); kiểm tra tree, FE package/AGENTS, BE README/Program/AppDbContext/IDriverTripGateway/auth/CORS. Snapshot không thay cho HEAD mới.
- Workspace YSuperApp/YSuperApp-WorkSpace-Tan ban đầu trống; tạo README và bộ tài liệu chỉ phạm vi YMo User; logo gốc 1254×1254 webp được đặt tại assets/brand/ymo-logo.webp, không dùng cho SuperApp.
- Ghi nhận yêu cầu FE linh hoạt, tránh monolith file; BE tuân thủ cấu trúc và ownership; không sửa FE/BE/Driver hoặc deploy.
- Kết quả: chỉ review source và tài liệu; không thực hiện lint, build, test, UAT, mobile build; không claim pass. Chưa kiểm chứng endpoint DEV. Commit bằng chứng chính là workspace revision chứa log này; xác minh tree/contents sau push.
- Next: 00-003, 00-004, rồi Phase 01.

## 22/12/2026 — Đối chiếu User–Driver (00-004)
- Task 00-004 TODO → IN_PROGRESS; 2/47 DONE không đổi. Đã review BE dev/Tan 1cd571419398, Quyen ef2462638281 và FE Driver main f87d244ff9416. Không chỉnh sửa source hay branch FE/BE/Driver.
- Bằng chứng: DriverVehicle/enum/SeatCount, seed Motorcycle=2, FE profile, session service, row lock repository, IDriverTripGateway, connection tracker/heartbeat, FE Driver history mock, gateway demo của Quyen. 
- Đã lập docs/06-USER-DRIVER-ALIGNMENT.md; D-015..D-017 PROPOSED (loại xe, owner Trip/dispatch, DriverSession); chưa có xác nhận của đồng nghiệp. Chi tiết offer/timeout/realtime để Phase 07/08.
- Kết quả: source review, không chạy build/test/DEV endpoint. Chưa chốt 00-004. Bước kế: Tân/Driver xác nhận, tiếp tục task 00-003 độc lập; không sửa shared files khi chưa đồng bộ dev.
- Bằng chứng commit: workspace revision chứa log này; link tài liệu có source refs.

## 22/12/2026 — Quy tắc xe, Trip và auto-accept
- Tân chốt Car4 đúng SeatCount=4, Car7 đúng SeatCount=7, gọi xe 4/7 chỗ; bỏ DriverSessionId trực tiếp khỏi Trip. D-015/D-017 CONFIRMED bởi Tân; D-016 ownership chờ hai bên; D-018 assignment riêng + Gateway join và D-019 ưu tiên auto-accept đề xuất, không coi Quyen đã xác nhận.
- Đề xuất auto-accept: eligibility/pref trước; nhóm gần pickup nhất (ETA hoặc khoảng cách, tolerance cấu hình), số completed trong ngày ít hơn, rating cao hơn, random tie; ưu tiên số chuyến thay doanh thu giai đoạn MVP.
- Đã sửa docs/06, architecture, scope, booking contract, AGENTS, ROADMAP, DECISIONS, PROGRESS và WORK-LOG; 00-004 vẫn IN_PROGRESS, 2/47 DONE. Không có thay đổi BE/FE/Driver hay kiểm thử runtime. Evidence: workspace revision chứa log.
- Next: chốt shared contracts với Driver; Phase 07 chốt auto-accept preference/radius/tolerance và test dispatch. Không triển khai session field trực tiếp trên Trip.

## 22/12/2026 — Đơn giản hóa tích hợp DriverSession (00-004)
- Tân thông báo Quyen chỉ cần hiển thị tổng số chuyến và tổng thời gian phiên; không cần danh sách từng chuyến theo phiên. D-020 CONFIRMED (phạm vi do Tân thông báo), D-018 SUPERSEDED: bỏ đề xuất bảng TripAssignment để nối phiên, tiếp tục D-017.
- Đối chiếu source Quyen: Entities/DriverSession.cs đã có CompletedTripCount/TotalOnlineSeconds/StartedAt/EndedAt; Interfaces/IDriverIntegrations.cs còn comment đọc Trip qua DriverSessionId; Services/DriverSessionService.cs giữ Closing tới khi không còn trip và lưu tổng khi finalize; DemoDriverTripGateway chỉ demo. Chưa sửa source Quyen.
- D-021 PROPOSED: active trip theo DriverId, completed theo khoảng thời gian và snapshot phiên; số chuyến/ngày độc lập session counter, giữ khóa/heartbeat/Closing. Cần chốt biên đếm sau timeout và callback với Quyen; không yêu cầu lịch sử Trip theo phiên. Không đánh đồng cutoff thời gian online với thời điểm finalize.
- Cập nhật docs/01, docs/02, docs/03, docs/06, AGENTS, DECISIONS, ROADMAP, PROGRESS, WORK-LOG. 00-004 vẫn IN_PROGRESS, 2/47 DONE; chỉ rà soát và cập nhật tài liệu, không sửa BE/FE/Driver, chưa build/test runtime.
- Next: xác nhận D-016/D-021 với Driver và mapping; 00-003 độc lập. Phase 07 chốt gateway + ranking.

## Mẫu nhật ký phiên mới
- Thời gian / Task ID / Status trước → sau:
- Repo / branch / base HEAD:
- Công việc / file thay đổi:
- Commit / PR / CI / deployed SHA:
- Kiểm thử: lệnh, môi trường, kết quả & bằng chứng:
- Phần chưa đạt / blocker / người cần phối hợp:
- Tiếp theo:
