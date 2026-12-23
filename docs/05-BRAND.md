# 05 — Nhận diện YMo

![Logo YMo nguyên bản](../assets/brand/ymo-logo.webp)

- Đây là logo chính thức **YMo (dịch vụ đặt xe)** do chủ dự án cung cấp ngày 22/12/2026. Không phải logo YSuperApp. Không dùng thay logo của host hay mini app khác.
- File nguồn giữ nguyên tại assets/brand/ymo-logo.webp (1254 × 1254, 26.886 bytes, SHA-256 f6f372019e0f3699d94751659c26f564329d89b0ca2095ac0caccbe58844dab5).
- Không tự chỉnh hình dạng, crop mất biểu tượng, đổi màu hoặc vẽ lại. Khi triển khai FE, tạo derivative phù hợp web favicon, splash, app icon adaptive/monochrome theo yêu cầu platform, kiểm tra legibility/safe area, vẫn giữ file nguồn. Nếu cần transparent variant, kiểm tra/chốt với người dùng.
- Logo gợi ý palette xanh đậm/xanh sáng với điểm nhấn cam; các giá trị hex UI, typography và design tokens chưa được chủ dự án chốt, cần xác định trong Phase 01 dựa trên thiết kế thực tế và độ tương phản.
- UI mobile-first/map-first; điều khiển dễ chạm, loading/error/permission/reconnect states rõ ràng; web responsive không chỉ phóng to giao diện điện thoại. Bản sắc riêng, không sao chép giao diện độc quyền của ứng dụng khác.

## Baseline triển khai 01-002 — 22/12/2026
- FE dev d11e3f1 sử dụng logo nguyên bản và bản PNG cùng kích thước cho favicon/icon/splash tooling, không vẽ lại/crop/đổi màu.
- Light: primary #1746D1, background #F4F7FB, surface #FFFFFF, text #142441. Dark: primary #A9C1FF, background #101A2B, surface #18243A, text #F3F6FF. Accent #F59A10/#FFB849. Đây là baseline đã triển khai để review, không ghi là chủ dự án đã duyệt từng hex.
- System sans; body 16, heading 32–44; control 48px tối thiểu; radius 12/24; nội dung tối đa 1240; tablet 768, desktop 1024. Chi tiết: [FE design system](../../YMo-FE-User/docs/DESIGN-SYSTEM.md) (liên kết workspace cục bộ).
- Contrast 8 cặp mỗi mode đạt AA; native mask/splash cần build/device Phase 11. Bản đồ/đặt xe vẫn chưa khả dụng, không trình bày placeholder như tích hợp thật.
