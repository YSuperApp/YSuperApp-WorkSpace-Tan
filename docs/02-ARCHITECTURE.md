# 02 — Kiến trúc và tích hợp

## Mô hình

    YSuperApp (sau này: danh tính, session, quyền dịch vụ)
                        │ init / grant / revoke
                        ▼
       YMo User (standalone hoặc embedded mini app)
              ┌─────────┼─────────┐
            Web         iOS     Android
              └─────────┼─────────┘
                   REST + SignalR
                        ▼
      YMo BE (.NET 8, PostgreSQL, EF Core)
      Customer | Booking/Trip | tích hợp Driver | Payment
                        │
             YMo Driver / dispatch / provider
     
- FE Expo/RN dùng một codebase, chia sẻ domain/state/API, UI phù hợp từng nền tảng. Không yêu cầu một cây thư mục cứng.
- SuperApp host chưa rõ stack, kiểu nhúng, issuer và bridge; không phụ thuộc giao diện host hoặc lựa chọn duy nhất (WebView vs native module). Tách giao diện Host/Session adapter, platform adapters và logic nghiệp vụ. Sẽ chốt tích hợp khi có hợp đồng host.
- YMo web có thể là mini app trong host (cần kiểm tra origin/bridge, điều hướng, quyền vị trí), native app có UI và tính năng hoạt động độc lập phù hợp store.

## Auth / session proposal
| Mode | Sử dụng | Giới hạn |
|---|---|---|
| Guest | Xem home, nhập điểm, báo giá nếu API cho phép | Không tạo booking, nhận dữ liệu cá nhân/tài xế |
| Dev | Session thử nghiệm có tài khoản test do backend cấp, whitelist, xác nhận môi trường | Chỉ DEV; mặc định off, fail closed ở prod, không dùng token hardcode, dữ liệu test riêng |
| SuperApp | Nhận grant/code thời hạn ngắn, một lần dùng, xác thực phía server/đổi lấy YMo session | Validate issuer/audience/signature/expiration/nonce/replay, scope/role và mapping stable external subject |

- Xác định customer theo principal đã xác thực, server liên kết issuer+subject (không chỉ phone/email hoặc customerId gửi từ FE). Không quản lý mật khẩu YSuperApp.
- Auth/session provider interface nên biểu diễn bootstrap, refresh/expire, logout/revoke và capability, không chứa logic đặt xe.
- Nếu host dùng OAuth/OIDC, ưu tiên authorization code + PKCE thích hợp public native, state/nonce, redirect allowlist; chưa khóa chuẩn trước khi host chốt. Embedded bridge phải xác minh nguồn và không chuyển token dài hạn qua query/deep link.
- Native: secure storage cho session phù hợp. Web: ưu tiên HttpOnly/Secure/SameSite cookie qua same-origin/BFF nếu chọn cơ chế này và xử lý CSRF; hoặc access token memory với refresh an toàn phù hợp kiến trúc. Không lưu long-lived credential trong localStorage. Không chia sẻ scheme hoặc khóa ký Driver/Admin.
- Customer API phải dùng policy riêng và ownership, từ chối sai role/expired/missing grant. Logout/đổi tài khoản clear cache, ngắt subscription.
- Production standalone trước SuperApp cần phương án xác thực thật được chủ dự án chốt; DEV mode không đủ điều kiện phát hành.

## FE và Web
- Expo Router theo convention src/app hiện có, route điều phối, tái sử dụng UI/logic theo trách nhiệm. Không nhồi một file nhiều chức năng. Dùng hook/service/component tách hợp lý thay vì template thư mục cứng.
- Native map và Web map khác API; interface dùng chung cho marker/polyline/viewport, permission/geolocation, điểm đón/tìm kiếm. Spike provider: độ phủ địa chỉ VN, routing, giá, quota, native/web SDK, điều khoản, giới hạn key và dữ liệu riêng tư.
- Không quyết định provider khi chưa có đánh giá/credential hợp lệ. Không dùng bản đồ mock trong UAT thật.
- Expo versioned docs: https://docs.expo.dev/versions/v58.0.0/ ; Expo Web: https://docs.expo.dev/deploy/web/ ; Expo Build: https://docs.expo.dev/build/introduction/ .
- Vercel: kiểm tra app.json (hiện web.output server), hosting adapter hoặc static export nếu các route phù hợp, không tự đổi output làm mất chức năng. Test deep links, hard refresh, mobile browser. EAS build profile dev/preview/production và signing bundle IDs cần chốt.
- Payment provider, promotion, pricing policy và map provider là quyết định mở; adapter để thay đổi không ảnh hưởng domain. Không mock thành công rồi báo tích hợp thật.

## Backend
- Đặt customer domain theo cấu trúc hiện hành YMo_BE. Controller nhận DTO, Service nghiệp vụ, Repository truy cập dữ liệu, AppDbContext EF.
- Customer/trip/quote/payment/rating theo cấu trúc YMo_BE và phạm vi Tân. D-049 bỏ cấm liên kết Trip–Session; tái sử dụng TripAssignment.DriverSessionId hiện hữu khi cần, không tạo quan hệ trùng lặp. Driver/Vehicle/session/online/statistics/income do Quyền sở hữu; Dispatch dùng trạng thái Driver/phiên và assignment hiện có, đếm Completed trong ngày cho xếp hạng. Không triển khai aggregate phiên/Closing/finalize thay Quyền. Common interface cần phối hợp đúng Phase; xem D-022/D-049 và docs/06-USER-DRIVER-ALIGNMENT.md.
- Cấu hình CORS: BE đã có AllowedClientOrigins và ClientOriginMiddleware, URL allowlist chính xác. Bảo đảm Vercel DEV đúng origin và local dev được cấp phép theo môi trường. Không mở * hoặc bỏ auth.
- Realtime: hub/group authorize customer/trip ownership, SignalR reconnect + snapshot API; event version/id để xử lý trùng/thứ tự, không phát thông tin khách hàng cho mọi client.
- REST là nguồn trạng thái authoritative, server validate quote expiration, driver status, state transition, idempotency booking/payment; transaction + unique constraint/locking tránh double assignment. Tránh chia sẻ dữ liệu riêng tư ngoài chuyến đang được phép.
- Error schema theo middleware hiện hữu; correlation ID, structured logging không có token/địa chỉ nhạy cảm, giới hạn tần suất API. Phân biệt code/test/dev demo/prod; không dùng mock trong quy trình thật.

## Nền tảng navigation/platform 01-003

FE giữ route entry mỏng trong src/app, screen composition tại src/features, UI dùng chung tại src/components/brand và metadata route tại src/navigation/routes.ts. Navigation adapter app-tabs.web.tsx dùng headless tabs/anchor/history của web; app-tabs.tsx dùng NativeTabs. Startup splash được Metro chọn qua src/platform/splash.ts và splash.web.ts, tránh gọi native API từ SSR. Theme/icon/safe-area dùng adapter hiện có. Expo Router tự quản lý initial/subsequent links với scheme ymouser; chưa thêm custom parser, host bridge hay Universal/App Links. Web fullHistory và aria-current đã kiểm chứng trong browser; kiểm chứng OS deep links trên thiết bị thuộc Phase 11. Chi tiết/handoff ở [FE NAVIGATION](../../YMo-FE-User/docs/NAVIGATION.md) (liên kết workspace cục bộ).

## API foundation 01-004

Transport/cache/error/deadline/config tại FE src/services/api; service cụ thể có decoder biên riêng, hiện chỉ có public health đã đối chiếu BE. Không tạo singleton client/cache dùng chung giữa SSR users. Session Phase02 sở hữu token memory, abort in-flight và xóa cache khi đổi identity; không tự xây auth/refresh trong transport. Cấu hình base origin lấy từ env công khai, không fallback sang URL/token hardcode. Chi tiết: [FE API client](../../YMo-FE-User/docs/API-CLIENT.md) (liên kết local). Client/test đã triển khai ở dev da49b7c; môi trường browser còn phụ thuộc phê duyệt bổ sung exact FE origin vào Render allowlist và public base URL trên Vercel. Không sửa code CORS hoặc Driver.

## Customer identity foundation02-001 (implemented)

CustomerBearer/Customer policy are registered additively, preserving Driver/Admin defaults. Identity is exactly one validated Customer principal mapped to case-sensitive opaque (iss,sub), not a FE-supplied ID/email/phone. Ownership compares both components. GET /api/customer/identity returns only the authenticated owner key through DTOs/Customers. No DB profile/local-ID table or migration added at this boundary. No CustomerJwt config means401 for Customer while Driver remains operational; unsafe partial or shared key/audience config fails closed. Program registration owner-approved, PR#1 merged dev42b7042, Render fail-closed checks verified. DEV issuance02-002 and host grant/mapping persistence integration remain separate planned phases.
