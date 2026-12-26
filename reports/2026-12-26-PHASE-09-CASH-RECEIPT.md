# Phase 09 — Tiền mặt và biên nhận chuyến (lát cắt đầu)
Ngày 26/12/2026 (Asia/Ho_Chi_Minh). Owner đã chốt D-057: cash-only, tài xế thu đủ tiền rồi bấm Hoàn thành; online để sau.

- 09-001 DONE: owner-approved policy.
- 09-002 DONE (core cash): đúng quote-bound cash, assigned Driver complete hợp lệ, trong transaction hiện hành ghi Paid + PaidAt. Trạng thái xử lý idempotent; wallet lỗi rollback cả trip/payment; không đánh dấu paid khi cancel, không backfill completed lịch sử. Không thay ví tài xế/commission/income/session, không thêm migration/provider.
- 09-003 IN_PROGRESS: DTO receipt optional chỉ completed, giữ driver active-only cũ, completed driver lấy đúng assignment completed; GET /api/customer/trips/latest-completed owner-scoped, phục hồi biên nhận chuyến gần nhất khi không có active. FE biên nhận mã chuyến, điểm đi/đến, thời gian, tổng cước server, tiền mặt và trạng thái thực thu; không phải hóa đơn thuế. Chưa kiểm thử paired live, không đánh dấu DONE.
- 09-004 TODO: đánh giá 1–5 sao, owner/completed/unique và cách cập nhật AverageRating/RatingCount cần phối hợp với Quyền, không sửa shared schema tự ý.
- Phase08 status core owner accepted. Còn marker trực tiếp Web Embed và ETA/tuyến pickup chưa triển khai; native/SDK marker code chưa device UAT, dữ liệu GPS cần cùng integration Redis/backends. Không mở lại Google Billing/quota.

| Kiểm tra | Kết quả |
|---|---|
| Backend Release | 0 warning/error |
| Backend focused xUnit | 37/37 isolated PostgreSQL17.12; cash, wrong owner, cancelled, concurrent/duplicate, wallet rollback/retry, Phase08 hub/tracking & Driver wallet regression |
| Frontend | lint/typecheck PASS, Node 119/119 |
| Expo exports | Web/iOS/Android PASS với fixture; Android parallel bị killed, rerun single max-workers2 PASS; không signed build/device UAT |
| BE Git | Tan 6e0d0bd02c19e383b6a13e567532e79358ff530b; [PR#26](https://github.com/YSuperApp/YMo-BE/pull/26) dev 8c282b60540dc485486f676fda595b6eae07b86f; tested tree 005d5f948d4ef692f5f4818f2e391e649d8dbaaf |
| Render | YMo-BE-DevT Live commit 8c282b6, dep-dcnijbgm7kps738bnbjg; /health HTTP200, guest GET latest-completed HTTP401 |
| FE Git | dev 3ea50291d948ecdcfe10a721602cafdf3b03cebe; tested tree e3983fd700592b9e54501818609e59fbc2861a62 |
| Vercel | SUCCESS exact SHA (GitHub status), /booking HTTP200; [deployment](https://vercel.com/tdrake11s-projects/ymo-fe-user/23frLj6J7LRdjUfzMFoBXvK5q9Nc) |
| Live payment | Chưa tạo chuyến/thu tiền thật bởi agent; không gọi provider, không backfill DB |

## UAT tiếp theo
Tài xế nhận chuyến → đến đón → bắt đầu → thu đủ tiền mặt → hoàn thành; User thấy completed/paid, số tiền bằng giá đã xác nhận, biên nhận chính xác; mở lại app khi không có chuyến active xem biên nhận gần nhất. Chuyến hủy không paid. Không sửa/tạo trạng thái bằng client. Owner xác nhận kết quả trước 09-003 DONE. Rating tiếp sau.
