# 06 — Thống nhất YMo User ↔ YMo Driver

Ngày 22/12/2026, cập nhật D-049 ngày 24/12/2026 · Task 00-004/07-001 · **Phạm vi và nguyên tắc đã được Tân xác nhận trực tiếp trong phiên làm việc.** Chi tiết kỹ thuật Phase 07/08 vẫn cần phối hợp với Quyền; tài liệu này không khẳng định Quyền đã duyệt những chi tiết chưa chốt hoặc các API đã tồn tại.

Tài liệu này thay thế các đề xuất trước về quyền sở hữu gateway/thống kê phiên. Không lấy chi tiết của Phase sau làm blocker cho nền tảng Customer/FE độc lập. Lịch sử đề xuất giữ trong DECISIONS/WORK-LOG và revision trước của tài liệu.

## 1. Loại xe

Giữ nguyên VehicleType và SeatCount của Driver, không sửa enum/schema Driver.

| Dịch vụ | Điều kiện theo dữ liệu Driver | Nhãn |
|---|---|---|
| Xe máy | VehicleType = Motorcycle; không tự thêm điều kiện SeatCount = 2 cho phân nhóm User | Xe máy |
| Ô tô 4 chỗ | VehicleType = Car, SeatCount = 4 | Ô tô 4 chỗ |
| Ô tô 7 chỗ | VehicleType = Car, SeatCount = 7 | Ô tô 7 chỗ |

SeatCount là số chỗ danh nghĩa của phương tiện. Không trừ tài xế để đổi nhãn thành 3/6 chỗ; không tự map Car 5/6/8/null vào nhóm 4/7. Những phương tiện ngoài nhóm sản phẩm không vì vậy bị sửa hồ sơ Driver thành invalid. Tên ServiceType nội bộ/DTO cụ thể chốt ở Phase 05.

## 2. Điều kiện nhận chuyến và điều phối

Backend Trip/Dispatch tìm kiếm, kiểm tra và gán chuyến, tận dụng cơ chế Driver hiện có. Trước khi gán phải kiểm tra tài xế và phương tiện được duyệt; đang online; phiên hoạt động còn hiệu lực; đúng loại xe; vị trí tài xế còn hiệu lực; chưa có chuyến đang phục vụ. Recheck trong transaction/khóa tương thích khi commit, không tin dữ liệu quyền/giá/trạng thái do FE tự khai.

Khi tài xế chủ động bật tự động nhận, ưu tiên tuần tự:

1. Gần điểm đón nhất, ưu tiên ETA đến điểm đón.
2. Ít chuyến Completed trong ngày hơn.
3. Đánh giá cao hơn.
4. Ngẫu nhiên nếu các tiêu chí trên tương đương.

Cho phép ngưỡng ETA có cấu hình để tạo nhóm tương đương; chưa ấn định 60 giây/500m hoặc công thức điểm. MVP dùng số chuyến, không dùng doanh thu. Số chuyến Completed trong ngày phục vụ thuật toán này là trách nhiệm Dispatch, không phải chức năng thống kê Driver. Biên ngày, fallback khi thiếu ETA/count, cách xử lý rating mới, tolerance, radius và kiểm thử thuật toán chốt tại Phase 07. Không giả số liệu unavailable là 0.

Không được gán hai tài xế cho một chuyến hoặc hai chuyến phục vụ đồng thời cho một tài xế. Khóa/transaction/constraint và idempotency cụ thể phải được kiểm chứng tại Phase 06/07, bao gồm race offline/timeout/accept và publish sau commit.

## 3. Nhận và từ chối

Đề xuất SignalR thông báo yêu cầu, REST thực hiện nhận/từ chối cho chế độ thủ công; chưa chốt path, event, payload, TTL/timeout hoặc retry. Khi auto-accept đã bật và đủ điều kiện, Backend được tự gán. Quyền sở hữu setting và endpoint Driver thuộc Quyền; không tự thêm field/setting Driver hoặc xây lại cơ chế đã có. Phối hợp chi tiết với Quyền tại Phase 07.

## 4. Trạng thái Trip và actor

Một Trip Service/lifecycle dùng chung trên Backend; FE không tự quyết định trạng thái. Tên trạng thái hiện là đề xuất, chốt với schema/contract ở Phase 06/07:

| Trạng thái đề xuất | Ý nghĩa / quyền thao tác |
|---|---|
| Searching | Backend đang tìm tài xế |
| NoDriver | Backend xác định chưa tìm được tài xế |
| DriverAssigned | Backend gán thành công |
| DriverArrived | Driver được gán xác nhận đã đến |
| InProgress | Driver được gán bắt đầu chuyến |
| Completed | Driver được gán hoàn thành; Backend kiểm tra và chốt |
| Cancelled | User/Driver hủy theo quyền, trạng thái và chính sách cho phép |

Backend kiểm tra actor, ownership, transition, version và idempotency. Endpoint Trip phía Driver phải gọi chung Trip Service, không xây nghiệp vụ Trip riêng. Payment state độc lập với Trip; chính sách thanh toán/hủy cụ thể không được suy diễn từ bảng trạng thái này.

## 5. Dữ liệu trao đổi

Sau gán thành công, User được xem tên, avatar, đánh giá tài xế, phương tiện/biển số, vị trí và ETA đến điểm đón. Driver được xem dữ liệu khách cần thiết, pickup/dropoff, route và fare theo chính sách. Giới hạn theo giai đoạn chuyến và quyền truy cập; không công khai hồ sơ/giấy tờ/định danh không cần thiết. DTO/path/error cụ thể chốt khi triển khai Phase tương ứng; không coi bảng này là API đã có.

## 6. Vị trí và realtime

Ưu tiên tái sử dụng SignalR và cơ chế cập nhật vị trí Driver hiện có, không tạo một hệ thống realtime độc lập nếu có thể dùng lại. REST snapshot là nguồn chính thức để khôi phục khi reconnect, mở lại app hoặc thiếu sự kiện. Không tái sử dụng hub Driver riêng bằng cách nới role/ownership cho Customer. Hub/group/event/payload, tần suất, freshness/privacy và fan-out cụ thể phối hợp Phase 08; nếu cơ chế location chưa có thì ghi dependency tại Phase đó.

## 7. DriverSession và thống kê — ranh giới bắt buộc

- **D-049 (24/12/2026): Tân bỏ quy tắc cấm liên kết Trip–Session, cho phép tái sử dụng liên kết hiện hữu nếu cần.** BE đã có TripAssignment.DriverSessionId, FK đúng DriverId/SessionId; giữ quan hệ hiện có, không cần thêm field/bảng trùng lặp. User DTO không cần session ID; server xác định phiên, không tin client. D-049 supersede phần cấm của D-011/D-017/D-022; không đổi ownership.
- Toàn bộ quản lý phiên, thống kê chuyến, thời gian hoạt động và thu nhập Driver do **Quyền** phụ trách. Tân không triển khai thuật toán tổng hợp theo cửa sổ phiên, finalize/Closing callback hoặc thay DriverSession/gateway thống kê thay Quyền.
- Trip/Dispatch dùng trạng thái Driver/phiên để kiểm tra eligibility khi nhận chuyến, reuse quan hệ assignment-session và gateway hiện có theo D-049; giữ cơ chế online/heartbeat/lock.
- Nếu offline hoặc phiên hết hiệu lực khi đang phục vụ: không gán chuyến mới, **không tự động hủy chuyến hiện tại**. Giữ nghiệp vụ Trip theo actor/state/policy; tận dụng cơ chế Driver có sẵn.
- Trip cung cấp dữ liệu chuyến qua hợp đồng tích hợp chung nếu Driver cần. Phần dữ liệu nào, cách truy vấn và ownership interface phối hợp khi cần, không tự thiết kế nghiệp vụ thống kê phiên cho Driver.
- Ngoại lệ về phạm vi dữ liệu: **Dispatch tự chịu trách nhiệm số chuyến Completed trong ngày để xếp ưu tiên điều phối**; đây không phải màn hình/báo cáo thống kê Driver. Không dùng doanh thu hoặc counter trong phiên thay cho dữ liệu đếm ngày của Dispatch.

## 8. Phân công và Git

| Phạm vi | Người phụ trách |
|---|---|
| Customer, Booking, Quote, Trip, Dispatch, payment, rating, toàn bộ FE User | Tân |
| Driver, Vehicle, DriverSession, xác thực Driver, online/offline, thống kê/thu nhập và endpoint dành riêng Driver | Quyền |
| Endpoint Trip phía Driver | Quyền xây endpoint mỏng gọi Trip Service dùng chung của Tân; chi tiết phối hợp đúng Phase |
| Program.cs, AppDbContext, migration/snapshot, shared interface/DTO/config | Phối hợp trước khi sửa, kiểm tra dev/nhánh đồng nghiệp và merge tuần tự; không ghi đè |

BE: làm Tan, PR vào dev, kiểm chứng Render. FE User: làm dev, kiểm chứng Vercel; một repo Expo/React Native/TypeScript/Router cho Web/iOS/Android, cấu trúc theo trách nhiệm, tránh file monolith. Không sửa code Driver hoặc nhánh Quyen. Không cần sửa Driver để hoàn tất tài liệu hoặc nền tảng FE.

## 9. Đối chiếu source và lịch phối hợp

**Checkpoint 24/12/2026:** BE dev bb51c89, Quyen e8c8e49 (notification changes), FE Driver main 7e72bc7. H3/Redis matcher, inbox, DriverDispatchService, DatabaseDriverTripGateway và TripAssignments hiện có; D-049 giải quyết khác biệt linkage. Xem [báo cáo/contract Phase07](../reports/2026-12-24-PHASE-07-001.md) và [PR #15](https://github.com/YSuperApp/YMo-BE/pull/15). Review/build/test chưa hoàn tất; không bật dispatch. Nội dung snapshot 22/12 dưới đây chỉ là lịch sử.

Fetch trong phiên xác nhận BE Tan/dev cùng 1cd5714193982d2c3f56f438cbe1bf4b17086b03, Quyen lúc fetch đầu phiên ef2462638281e130d714b29901190672dd72d0e4; kiểm tra cuối phiên ref đã tới cd410e2dea7a11454f1068162d4d40eb069d8aaf (default unrated Driver rating = 5, có migration/snapshot riêng); FE User dev fce68b7e71353642382e916ebdd1144fcd05cea9. Workspace đã fast-forward tới 2229d1e9852ae0bca3c4f0ce5f4a9c8cffce9862, giữ bằng chứng runtime local từ phiên trước.

- DriverVehicle và enum đã có Motorcycle/Car, SeatCount nullable; không cần đổi schema Driver để ghi quyết định mapping.
- DriverRepository có DriverProfiles row lock; session service có online/heartbeat/Closing; policy mở phiên có điều kiện không còn phiên mở nên không được gọi nguyên xi để dispatch.
- IDriverTripGateway.ReadSessionAsync(driverId, sessionId) và comment hiện vẫn giả định Trip theo DriverSessionId, trong khi dev chưa có Trip entity/API thật. Đây là **khác biệt tích hợp đã ghi nhận**, cần phối hợp với Quyền ở Phase 07, không phải quyền tự sửa interface hoặc thêm liên kết Trip–Session. Quyen có thay đổi demo gateway/DI/session và default rating/migration chưa merge; không lấy demo làm bằng chứng UAT thật. Kiểm tra cuối phiên xác nhận chữ ký/comment gateway không đổi trên cd410e2; không merge, sửa hay áp dụng migration của Quyền.
- Trong các interface/entity Driver đã review chưa thấy contract vị trí hoặc preference auto-accept authoritative. Chỉ xác nhận sau khi phối hợp code hiện hữu; không dựng duplicate hoặc coi chúng đã triển khai.
- Snapshot FE Driver từ tài liệu cũ chỉ là bằng chứng lịch sử, không được coi là mới fetch trong phiên này.

| Phase | Việc phối hợp còn lại | Có chặn nền tảng User không? |
|---|---|---|
| 05 | Typed vehicle service/quote contract và fare | Không chặn Phase 01 |
| 06 | Trip schema không liên kết session, state/DTO/actor/cancellation policy | Chỉ chặn phần Trip phụ thuộc |
| 07 | Driver setting/eligibility freshness, common interface, lock order, manual/auto acceptance, TTL/retry/ranking details | Chỉ chặn phần Dispatch phụ thuộc |
| 08 | Location/hub/event/payload/privacy và reconnect | Chỉ chặn tracking/realtime phụ thuộc |
| 09 | Payment/rating policy và dữ liệu liên quan | Không chặn nền tảng |

Task 00-004 hoàn tất ở mức thống nhất phạm vi, nguyên tắc, owner và dependencies theo xác nhận của Tân. Không có claim API/dispatch/concurrency/Driver UAT đã hoàn thành. Những kiểm chứng đó thuộc Task Phase 06–08.
