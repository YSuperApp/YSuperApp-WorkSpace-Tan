# Phase 08 — Owner nghiệm thu core DEV
Ngày 26/12/2026 (Asia/Ho_Chi_Minh).
- Tân xác nhận: “Bọn tôi đã kiểm thử rồi”; tiếp theo: “Tất cả trạng thái cập nhật bình thường và ổn định”.
- Theo phạm vi core đã thống nhất, 08-001–004 DONE (D-056). Trọng tâm trạng thái Driver nhận chuyến / đến điểm đón / bắt đầu / hoàn thành được User đồng bộ. Không thay workflow hoặc nguồn quyền Driver.
- Bằng chứng trước nghiệm thu: BE PR#25 dev 9a7aeb9614a3bc0abeca043cdf41c3d99d9d26ba, Render Live và guest negotiate HTTP401; FE dev 541bbf529b9ef032369b289ac94c0d6c087bf65d Vercel SUCCESS. 16/16 xUnit +117/117 Node, lint/typecheck và Web/iOS/Android exports PASS (fixture/synthetic GPS; not signed device).
- Source fetch read-only khớp các SHA trên; owner không cung cấp chính xác deployed SHA của phiên UAT hoặc trace chi tiết từng ca. Agent không chạy lại chuyến thật hay ghi DB. Không khẳng định riêng GPS marker/ETA, refresh/reconnect/device, negative cases hoặc topology đã được nghiệm thu; các giới hạn D-043/D-053/D-055 tiếp tục theo dõi Phase11.
- Tiến độ: 33/47 DONE (70,2% theo số task), 2 BLOCKED Phase03 hoãn; tiếp 09-001, cash-first theo lựa chọn owner.
