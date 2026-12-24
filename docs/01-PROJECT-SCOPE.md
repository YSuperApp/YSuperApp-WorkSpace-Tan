# 01 — Tổng quan và phạm vi YMo User

## Mục tiêu
YSuperApp là nền tảng nhiều mini app. Mini app ưu tiên đầu tiên là YMo – dịch vụ đặt xe (khách hàng). Người dùng sau này đăng nhập tại YSuperApp và mở YMo qua session/cấp quyền; không phải đăng nhập lại. Hiện YSuperApp chưa có, do đó YMo phải phát triển và test độc lập, vẫn chuẩn bị điểm tích hợp.
 
## Yêu cầu đã chốt
- Web App, ứng dụng iOS và Android từ một repository FE, có đường phát hành App Store và Google Play.
- Không phát triển hoàn chỉnh đăng ký/đăng nhập YMo độc lập ở giai đoạn hiện tại; không bỏ bảo mật backend.
- BE hiện C#/.NET 8; làm chung đồng nghiệp, nhánh Tan → dev → Render. FE chỉ Tân, làm dev → Vercel.
- Giữ cấu trúc BE/conventions đang có; tránh conflict, không đụng module đồng nghiệp. FE không ép cây thư mục, chỉ tránh file quá lớn chứa mọi thứ.
- Logo do chủ dự án cung cấp là **YMo**, không phải logo chung YSuperApp.

## Phạm vi sản phẩm
- Trang chủ bản đồ, GPS, tìm điểm đến/đón; điều chỉnh địa chỉ bằng bản đồ/nhập tay.
- Tuyến đường, dự kiến quãng đường/thời gian, báo giá có TTL theo xe máy/ô tô 4 chỗ/ô tô 7 chỗ.
- Xác nhận booking, thanh toán/ưu đãi theo phạm vi được chốt; điều phối tìm tài xế, tìm lại/đổi loại xe/hủy.
- Trạng thái tài xế đang đến/đã đến/bắt đầu/hoàn thành, vị trí và thông tin tối thiểu được phép, reconnect/restore.
- Thanh toán, đánh giá, lịch sử chuyến, hỗ trợ, thông tin khách hàng và xử lý ngoại lệ.
- Guest/Dev/SuperApp session flow; Android/iOS/web responsive; test và readiness store.
- Ngoài scope: xây YSuperApp tổng, Driver UI, hệ thống quản trị toàn diện, ví YSuperApp/payment production/chính sách giá chưa được chốt; chỉ phối hợp các dependency.

## Snapshot GitHub 22/12/2026
| Repo/branch | HEAD tại thời điểm đọc |
|---|---|
| [FE dev](https://github.com/YSuperApp/YMo-FE-User/tree/dev) | fd6f6b2bb5875a43187a35aeda0e1b3ee3b0a176 |
| [BE Tan](https://github.com/YSuperApp/YMo-BE/tree/Tan) | 1cd5714193982d2c3f56f438cbe1bf4b17086b03 |
| [BE dev](https://github.com/YSuperApp/YMo-BE/tree/dev) | 1cd5714193982d2c3f56f438cbe1bf4b17086b03 |
| [BE Quyen](https://github.com/YSuperApp/YMo-BE/tree/Quyen) | ef2462638281e130d714b29901190672dd72d0e4 |

- FE repo Expo starter (src/app/index.tsx, explore.tsx, AGENTS.md); package.json: Expo ~58.1.4, RN 0.88.2, React 19.3, Expo Router, RN Web; app.json web.output = server, chưa xác minh cấu hình deploy. Kiểm tra version thực tế trước khi cài thêm dependency.
- BE README convention: Controllers/Customers, Drivers, Admin; DTOs, Entities, Data/Configurations, Services, Interfaces, Repositories, Hubs, Middlewares, Migrations. .NET 8, EF Core, Npgsql PostgreSQL, SignalR.
- Trong dev đã có DriverAccount/Profile/Vehicle/Documents/Session và tài xế/admin JWT scheme; Customers mới .gitkeep; IDriverTripGateway đang có implementation UnavailableDriverTripGateway (Quyen có demo gateway riêng). Xác thực trạng thái mới nhất trước khi xây booking thật.
- Giữ VehicleType/SeatCount của Driver: Motorcycle, Car4=Car/4, Car7=Car/7, số chỗ danh nghĩa; D-049 cho phép reuse TripAssignment.DriverSessionId hiện có; không cần nhân đôi quan hệ hoặc đưa session ID vào DTO User. Tân phụ trách Trip/Dispatch; Quyền phụ trách toàn bộ Driver/session/statistics/income. Dispatch đếm Completed trong ngày riêng cho thuật toán ưu tiên. Chi tiết D-022 (ownership) / D-049 (linkage) và docs/06-USER-DRIVER-ALIGNMENT.md.
- So sánh dev...Quyen lúc khảo sát: Quyen trước 1 commit, khác Program.cs, Services/DemoDriverTripGateway.cs, Services/DriverSessionService.cs, appsettings.json, compose.yaml. Chỉ là snapshot, không mặc nhiên còn đúng.
- Render: https://ymo-be-devt.onrender.com/ ; FE Vercel: https://ymo-fe-user.vercel.app/ . Chưa xác minh health/smoke, build hay deployment mapping.

## Công nghệ đề xuất (chưa phải quyết định bắt buộc)
Zustand nếu state nghiệp vụ cần shared store; TanStack Query khi data fetching cần cache/invalidation; SignalR dùng package client tương thích; Expo Location và storage native an toàn; Map adapter native/web; Playwright web e2e, Maestro mobile E2E, kiểm thử unit/integration theo khả năng môi trường. Thêm lib khi có nhu cầu và đã kiểm tra tương thích SDK, không cài đồng loạt vì tài liệu đề xuất.
