# YMo User — Tiến độ dự án

**Cập nhật:** 22/12/2026 (Asia/Ho_Chi_Minh) — đơn giản hóa DriverSession: tổng số chuyến và tổng thời gian  
**Tiến độ checklist:** 2/47 task DONE (4.3% số lượng task, không phải phần trăm khối lượng/thời gian).  
**Đang làm thực tế:** 00-004 IN_PROGRESS — Tân chốt Car4=4, Car7=7 và Trip không chứa DriverSessionId; phiên chỉ tổng số chuyến/tổng thời gian, không bảng nối Trip–Session; [gateway aggregate và ranking auto-accept đề xuất](docs/06-USER-DRIVER-ALIGNMENT.md). Chờ xác nhận phân công/contract với Driver. Chưa code.  
**Tiếp theo:** 00-003 xác minh Render/Vercel + build baseline (độc lập); thống nhất D-016/D-021 và mapping với Driver để hoàn tất 00-004. D-019 ranking, offer/location/realtime chốt ở Phase 07–08.  
**Nguồn trạng thái:** [ROADMAP](planning/ROADMAP.md). Chạy python3 scripts/progress.py để tính lại từ roadmap, cập nhật trang này sau mỗi task.

| Phase | Nội dung | DONE/tổng | Trạng thái |
|---|---|---:|---|
| 00 | Khởi tạo quản trị dự án | 2/4 | IN_PROGRESS |
| 01 | Nền tảng FE universal | 0/4 | TODO |
| 02 | Customer session & SuperApp adapter | 0/4 | TODO |
| 03 | Trang chủ, bản đồ, vị trí | 0/4 | TODO |
| 04 | Điểm đón và tuyến đường | 0/3 | TODO |
| 05 | Loại xe và giá dự kiến | 0/4 | TODO |
| 06 | Đặt xe: xác nhận, thanh toán/ưu đãi | 0/4 | TODO |
| 07 | Tìm và ghép nối tài xế | 0/4 | TODO |
| 08 | Theo dõi chuyến và realtime | 0/4 | TODO |
| 09 | Hoàn thành, thanh toán và đánh giá | 0/4 | TODO |
| 10 | Lịch sử, hồ sơ, hỗ trợ | 0/3 | TODO |
| 11 | UAT, mobile builds và tích hợp | 0/5 | TODO |

## Done gần nhất (chỉ tài liệu)
- 00-001: rà soát GitHub, ghi baseline và chốt boundary, xem docs/01-PROJECT-SCOPE.md.
- 00-002: bộ tài liệu workspace, logo gốc, roadmap và template; bằng chứng commit workspace chứa các file này.

## Code/Deploy (chưa xác minh runtime)
| Target | Repo/branch baseline | Tình trạng |
|---|---|---|
| BE | dev và Tan @ 1cd571419398 | Có module Driver; customer booking chưa triển khai; không thay đổi BE |
| FE | dev @ fd6f6b2bb587 | Expo starter; không thay đổi FE |
| Render | https://ymo-be-devt.onrender.com/ | Chưa có health/build/deploy evidence |
| Vercel | https://ymo-fe-user.vercel.app/ | Chưa có smoke/build/deploy evidence |
| iOS | Chưa có build evidence | TODO |
| Android | Chưa có build evidence | TODO |

## Phụ thuộc / rủi ro mở (chưa xác định blocked task)
- YSuperApp chưa có host contract/login; xây adapter/DEV trước, production auth integration sau.
- BE dùng chung; D-015/D-017/D-020 đã chốt bởi Tân, D-018 SUPERSEDED, D-016/D-019/D-021 PROPOSED. Gateway thật chưa có; cần thống nhất active-trip lookup theo DriverId và aggregate theo cửa sổ phiên (không có DriverSessionId trên Trip hoặc bảng nối phiên), owner/guard, mapping, auto-accept preference/ranking; Quyen commit chưa merge, diff shared files trước khi code.
- Provider bản đồ, payment, price/cancellation/promotions, store credentials/identifiers chưa chốt.
- Chưa xác nhận deployment configuration/health hoặc quyền runtime của môi trường.
- Chưa có ETA đáng tin cậy; không ước lượng dựa trên tỷ lệ task đơn thuần.

## Reporting rule
Mỗi phiên cập nhật: task ID/status, DONE/tổng, task mới, commit/PR, test/build/deploy evidence, lỗi/giới hạn, blocker, next action. Không chứng minh được = chưa DONE. Nhật ký chi tiết tại WORK-LOG.md.
