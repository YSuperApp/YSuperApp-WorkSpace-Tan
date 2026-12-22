# Decision log — YMo User

| ID | Trạng thái | Quyết định / vấn đề | Nguồn / lý do |
|---|---|---|---|
| D-001 | CONFIRMED | YMo là mini app đặt xe thuộc YSuperApp, phát triển độc lập trước do host chưa có | Yêu cầu Tân |
| D-002 | CONFIRMED | Host quản lý login, YMo nhận session/quyền; tạm để ngỏ UI đăng ký/đăng nhập | Yêu cầu Tân |
| D-003 | CONFIRMED | Một repo FE cho Web/iOS/Android; BE C# | Yêu cầu Tân |
| D-004 | BASELINE | Tiếp tục Expo/React Native/TypeScript/Expo Router (repo đã khởi tạo); không tự thay framework | Khảo sát package.json; phương án đề xuất |
| D-005 | CONFIRMED | BE Tan → dev Render; FE dev Vercel; tránh code đồng nghiệp và giữ cấu trúc BE | Yêu cầu Tân |
| D-006 | CONFIRMED | Cấu trúc FE linh hoạt; không gom UI/logic/API vào một file khổng lồ; không ép cây thư mục | Yêu cầu Tân bổ sung 22/12/2026 |
| D-007 | CONFIRMED | Logo được cung cấp là YMo, không phải YSuperApp | Tân xác nhận 22/12/2026 |
| D-008 | PROPOSED | Guest/Dev/SuperApp session adapter; Dev gate server, fail-closed prod | Đề xuất kỹ thuật; chốt host contract khi có |
| D-009 | OPEN | Map/geocoding/routes provider, quota, key restriction, điều khoản | Spike Phase 03, cần lựa chọn |
| D-010 | OPEN | Phương thức thanh toán, giá/cước/phí hủy/ưu đãi, ví YSuperApp tương lai | Cần thống nhất kinh doanh & provider |
| D-011 | OPEN | Hợp đồng Driver: vehicle capacity, assignment lock, session, trip states, location, events | Phối hợp người làm BE Driver |
| D-012 | OPEN | Auth issuer/audience/bridge/host tech, grant scopes, production standalone auth | Chờ YSuperApp/owner; chưa phát hành public |
| D-013 | OPEN | App bundle identifiers, signing/account store, brand token, release configuration | Phase 01/11 |
| D-014 | PROPOSED | Zustand/TanStack Query/Playwright/Maestro nếu phù hợp phiên bản và nhu cầu | Không bắt buộc cài trước khi spike/test |
| D-015 | CONFIRMED | Giữ VehicleType/SeatCount: Car4 đúng SeatCount=4, Car7 đúng SeatCount=7; UI gọi xe 4/7 chỗ, không trừ/đổi sang 3/6 hay map 5 vào 4 | Tân xác nhận 22/12/2026; thông báo Driver; [chi tiết](docs/06-USER-DRIVER-ALIGNMENT.md) |
| D-016 | PROPOSED | Tân sở hữu lõi Trip/dispatch, Quyen sở hữu Driver/domain và endpoint Driver, shared files review tuần tự | [Phân công](docs/06-USER-DRIVER-ALIGNMENT.md), chờ hai bên |
| D-017 | CONFIRMED | **Trip không có DriverSessionId**; không thêm trường session tương đương vào Trip/Trip DTO User | Tân xác nhận 22/12/2026; [chi tiết](docs/06-USER-DRIVER-ALIGNMENT.md) |
| D-018 | SUPERSEDED | TripAssignment tách riêng liên kết TripId/DriverId/DriverSessionId; gateway đọc join, cùng driver lock/heartbeat guard, Closing chờ trip terminal + TripSettled sau commit | Đề xuất cũ, bị thay thế bởi D-020/D-021; không triển khai bảng nối phiên |
| D-019 | PROPOSED | Auto-accept lọc eligibility + preference trước, gần pickup nhất (nhóm ETA/distance), ít completed hôm nay, rating cao, random tie; MVP dùng số chuyến thay doanh thu | Thứ tự Tân tham khảo, [phương án](docs/06-USER-DRIVER-ALIGNMENT.md) cần chốt có cấu hình ở Phase 07 |

| D-020 | CONFIRMED | Phiên chỉ hiện tổng số chuyến đã hoàn thành và tổng thời gian; không thống kê danh sách chuyến theo phiên, không tạo bảng nối Trip–Session (kể cả TripAssignment chỉ để nối phiên). DriverSessionId không nằm trong Trip. | Tân thông báo phạm vi Quyen ngày 22/12/2026; thay thế D-018 |
| D-021 | PROPOSED | Gateway dùng DriverId để kiểm tra chuyến chưa terminal, đếm completed theo cửa sổ phiên/ ngày; lưu tổng khi finalize, giữ Closing và khóa hiện có; thời gian online độc lập biên đếm khi hoàn thành sau timeout. Không join bảng nối. | [Chi tiết kỹ thuật](docs/06-USER-DRIVER-ALIGNMENT.md), chờ phối hợp Quyen |

Thêm mỗi quyết định theo ID tăng dần; ghi ngày, người xác nhận, ảnh hưởng/phạm vi và tài liệu/Task ID liên quan. Không xóa lịch sử quyết định.
