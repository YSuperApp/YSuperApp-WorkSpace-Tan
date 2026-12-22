# YSuperApp WorkSpace – Tan | YMo User

Workspace quản lý phạm vi công việc của Tân cho YMo – mini app đặt xe thuộc hệ sinh thái YSuperApp. Đây là nguồn tài liệu điều phối, không phải repository chứa mã nguồn ứng dụng.

![Logo chính thức của YMo](assets/brand/ymo-logo.webp)

**Lưu ý:** Hình trên là logo YMo, không phải logo YSuperApp.

## Bắt đầu ở đây

1. [AGENTS.md](AGENTS.md) – quy tắc bắt buộc cho Codex.
2. [Tổng quan và phạm vi](docs/01-PROJECT-SCOPE.md) – yêu cầu, stack, hiện trạng.
3. [Kiến trúc và tích hợp](docs/02-ARCHITECTURE.md) – standalone/mini app, auth, FE/BE.
4. [Luồng và hợp đồng nghiệp vụ](docs/03-BOOKING-CONTRACT.md) – đặt xe, trạng thái, giao tiếp Driver; [đề xuất thống nhất 3 điểm User–Driver](docs/06-USER-DRIVER-ALIGNMENT.md).
5. [Git workflow, triển khai và kiểm thử](docs/04-DEVELOPMENT-WORKFLOW.md).
6. [Thương hiệu YMo](docs/05-BRAND.md).
7. [Roadmap và danh sách task](planning/ROADMAP.md) – mã Phase/Task, tiêu chí nghiệm thu, trạng thái.
8. [PROGRESS.md](PROGRESS.md) – tổng quan tiến độ, việc tiếp theo, blocker, bằng chứng.
9. [WORK-LOG.md](WORK-LOG.md) – nhật ký theo ngày, thay đổi và kiểm thử.
10. [DECISIONS.md](DECISIONS.md) – quyết định đã chốt và vấn đề cần thống nhất.
11. [Mẫu báo cáo công việc](reports/REPORT-TEMPLATE.md), [mẫu task](planning/TASK-TEMPLATE.md).

## Repositories & môi trường

| Repository | Nhánh làm việc | Đích kiểm thử |
|---|---|---|
| [YMo-BE](https://github.com/YSuperApp/YMo-BE) | Tan → PR vào dev | [Render DEV](https://ymo-be-devt.onrender.com/) |
| [YMo-FE-User](https://github.com/YSuperApp/YMo-FE-User) | dev | [Vercel DEV](https://ymo-fe-user.vercel.app/) |
| [YMo-FE-Driver](https://github.com/YSuperApp/YMo-FE-Driver) | Ngoài phạm vi ghi mã nguồn | Phối hợp hợp đồng tích hợp |
| [YSuperApp-WorkSpace-Tan](https://github.com/YSuperApp/YSuperApp-WorkSpace-Tan) | main – tài liệu của Tân | GitHub |

## Trạng thái khởi tạo

Baseline: 22/12/2026 (Asia/Ho_Chi_Minh). Hiện chỉ thiết lập tài liệu và rà soát repository; chưa có bằng chứng build, deploy hoặc UAT nghiệp vụ khách hàng. Luôn kiểm tra HEAD mới nhất trước khi làm việc. Roadmap là danh sách thực thi chính; PROGRESS tóm tắt từ roadmap, không phải tiến độ tự ước lượng.
