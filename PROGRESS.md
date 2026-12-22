# YMo User — Tiến độ dự án

**Cập nhật:** 22/12/2026 (Asia/Ho_Chi_Minh) — đối chiếu User–Driver  
**Tiến độ checklist:** 2/47 task DONE (4.3% số lượng task, không phải phần trăm khối lượng/thời gian).  
**Đang làm thực tế:** 00-004 IN_PROGRESS — đã review source BE dev/Tan/Quyen và FE Driver; lập [đề xuất 3 điểm cần thống nhất](docs/06-USER-DRIVER-ALIGNMENT.md), chờ xác nhận Tân/Driver. Chưa code.  
**Tiếp theo:** 00-003 xác minh Render/Vercel + build baseline (độc lập); chốt D-015..D-017 giữa Tân/Driver để hoàn tất 00-004. Offer/location/realtime chốt ở Phase 07–08.  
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
- BE dùng chung; D-015..D-017 đang PROPOSED. Driver SeatCount chưa có quy ước rõ; gateway thật chưa có; cần thống nhất owner/guard/session, Quyen commit chưa merge, diff shared files trước khi code.
- Provider bản đồ, payment, price/cancellation/promotions, store credentials/identifiers chưa chốt.
- Chưa xác nhận deployment configuration/health hoặc quyền runtime của môi trường.
- Chưa có ETA đáng tin cậy; không ước lượng dựa trên tỷ lệ task đơn thuần.

## Reporting rule
Mỗi phiên cập nhật: task ID/status, DONE/tổng, task mới, commit/PR, test/build/deploy evidence, lỗi/giới hạn, blocker, next action. Không chứng minh được = chưa DONE. Nhật ký chi tiết tại WORK-LOG.md.
