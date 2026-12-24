# AGENTS.md — YMo User / Workspace Tan

## 1. Phạm vi và ưu tiên
- Dự án YSuperApp, nhiệm vụ của Tân là YMo User (khách đặt xe). YMo là Mini App có thể chạy độc lập; YSuperApp chưa có.
- Đọc README.md, PROGRESS.md, planning/ROADMAP.md, DECISIONS.md và tài liệu liên quan trước khi triển khai.
- Đọc AGENTS.md của repository đích và hướng dẫn thư mục con. Quy tắc của repo đích vẫn phải được tôn trọng; nếu mâu thuẫn hoặc cần sửa hợp đồng dùng chung, báo chủ dự án.
- Không tự mở rộng sang ứng dụng Driver/Admin hay hệ thống YSuperApp tổng. Phối hợp với người phụ trách khi cần hợp đồng tích hợp.
- Không thay đổi mục tiêu, stack, provider, tên thương hiệu, API đã được các bên thống nhất mà không ghi quyết định và xin ý kiến nếu ảnh hưởng lớn.

## 2. Quy tắc Git
- Workspace: tài liệu ở main của YSuperApp-WorkSpace-Tan. Không đưa source build hay secrets vào đây.
- BE YMo-BE: chỉ ghi mã nguồn trên nhánh Tan; đồng bộ dev an toàn trước khi bắt đầu; PR Tan → dev, kiểm thử Render sau merge. Không push thẳng dev/main, force-push, reset --hard, ghi đè công việc của người khác hay tự ý merge main.
- FE YMo-FE-User: phát triển trực tiếp nhánh dev, kiểm thử Vercel; không tự ý merge main. Kiểm tra dirty tree, fetch, xác nhận branch và remote đúng trước mỗi lần ghi.
- FE Driver chỉ đọc hợp đồng khi cần. Không sửa nhánh Quyen, không sửa source Driver. Mọi thay đổi BE dùng chung (Program.cs, AppDbContext, migration snapshot, auth, enum, driver sessions, config) cần diff tối thiểu, kiểm tra thay đổi đồng nghiệp, thống nhất nếu có xung đột. Không tự giải quyết conflict bằng cách bỏ phần của họ.
- Không commit API keys, signing keys, credentials, dữ liệu thật, token, địa chỉ cá nhân, log nhạy cảm, bin/obj/node_modules. Repository workspace hiện public; tài liệu chỉ chứa thông tin phù hợp để công khai.

## 3. Mã nguồn Frontend
- Giữ Expo/React Native/TypeScript và Expo Router hiện có; một repo cho Web, iOS, Android. Theo phiên bản package.json và AGENTS.md FE, kiểm chứng tài liệu SDK tương ứng trước khi dùng API; cài Expo dependencies bằng expo install.
- **Yêu cầu chủ dự án: tránh gom toàn bộ màn hình, UI, state, nghiệp vụ, API vào một file lớn.** Tách theo trách nhiệm và khả năng tái sử dụng/kiểm thử. Route nên điều phối, component render UI, service/API lo giao tiếp, hook hoặc module nghiệp vụ xử lý logic khi hợp lý. Cấu trúc cụ thể linh hoạt, ưu tiên cấu trúc repo hiện có. Không bắt buộc một cây thư mục cứng, không áp số dòng máy móc, không tách vụn không cần thiết.
- Cùng dùng logic nghiệp vụ, type và thành phần UI khi hợp lý; chỉ dùng lớp riêng .web/.native nếu API platform thật sự khác nhau. Không giả lập bản đồ hoặc giao dịch thật mà trình bày như đã tích hợp.
- Mobile-first, map-first, desktop responsive; dùng đúng logo YMo (assets/brand/ymo-logo.webp tại workspace). Tuyệt đối không coi đây là logo SuperApp. Không nhân bản giao diện thương mại cụ thể.
- Không tự dựng module đăng ký/đăng nhập production cho YMo: chuẩn bị adapter SuperApp, Dev Mode server-gated, guest chỉ chức năng công khai được phép. Không dùng token dài hạn trong URL, không hardcode token và không bypass API bảo vệ.

## 4. Mã nguồn Backend
- Giữ ASP.NET Core .NET 8, EF Core/PostgreSQL, conventions và namespace YMo_BE; Controller → Service → Repository → AppDbContext.
- Ưu tiên file mới và API khách hàng tại Controllers/Customers, DTO/Entity/Interface/Service/Repository/Configuration theo cấu trúc hiện hành; không tái cấu trúc module Driver.
- BE quyết định giá/chuyến đi/trạng thái, customer ownership, role/scope; API must authorize và validate. Không tin giá, quyền, tài xế hoặc trạng thái do client tự khai báo. Idempotency cho đặt xe/thanh toán, xử lý cạnh tranh nhận chuyến, webhook theo provider, audit/log không chứa secrets.
- Tuân thủ docs/06-USER-DRIVER-ALIGNMENT.md và quyết định mới nhất: D-049 (24/12/2026) bỏ quy tắc cấm liên kết Trip–Session; tái sử dụng TripAssignment.DriverSessionId hiện có khi cần, kiểm tra đúng Driver/phiên ở server. Không thêm quan hệ trùng lặp nếu cấu trúc hiện có đủ; User DTO không cần session ID. Quyền sở hữu toàn bộ nghiệp vụ Driver/Vehicle/session/auth/online/statistics/income; Tân tái sử dụng trạng thái Driver/phiên, assignment và interface chung cho dispatch; không tự thay thống kê/phiên của Quyền. Dispatch tự đếm Completed trong ngày cho ranking, không làm thống kê phiên. Giữ gateway Driver hiện có; phối hợp Phase 07 trước thay đổi shared contract; không tự triển khai aggregate/finalize/callback Driver. Car4 đúng SeatCount=4, Car7=7; không đổi enum hoặc nhãn 3/6 chỗ. Các chi tiết Phase 07/08 không chặn nền tảng độc lập.
- Thêm migration tiến tới, kiểm tra dev/migration của đồng nghiệp, không đổi schema destructive hay chạy migration DB thật ngoài phạm vi được phép.

## 5. Quy tắc thực thi và báo cáo
1. Chọn Task ID từ planning/ROADMAP.md; ghi IN_PROGRESS, phạm vi FE/BE/Workspace, điều kiện nghiệm thu. Đối chiếu HEAD thực tế.
2. Thực hiện lát cắt nhỏ, đầy đủ nghiệp vụ; tránh thay đổi ngoài scope. Nếu phát hiện bug ngoài scope, ghi task riêng.
3. Chạy lint, typecheck, test/build phù hợp; ghi lệnh, kết quả thực, lỗi/giới hạn; test DEV và end-to-end nếu task yêu cầu. Không gọi là DONE khi chỉ code xong, chỉ mock hoặc chưa kiểm chứng tiêu chí.
4. Nếu thiếu thông tin/credential hoặc phụ thuộc Driver/SuperApp, đánh BLOCKED (ghi nguyên nhân, người/việc cần unblock, phần còn có thể làm), chuyển task độc lập phù hợp. Không lặp vô hạn trên một blocker.
5. Cập nhật đồng thời ROADMAP (trạng thái từng task), PROGRESS (tổng quan/việc kế), WORK-LOG (ngày, diff/commit/PR, build/test, DEV evidence), DECISIONS nếu có quyết định mới. Tạo báo cáo theo templates khi người dùng yêu cầu.
6. Mỗi lần trả lời tiến độ phải nêu task hiện tại, số DONE/tổng thực tế, phần còn lại, blocker, bước kế và bằng chứng; không bịa thời gian/kết quả hay phần trăm.
7. Không kết thúc một task mà bỏ qua kiểm chứng; nếu không thể kiểm tra, nêu rõ. Đối với thao tác deploy/merge, xác nhận đúng nhánh, CI và chỉ thực hiện trong phạm vi được giao.

Không tự đưa tính năng thử nghiệm lên production. Các mô tả API, event, entity trong docs là **đề xuất cần chốt/đối chiếu code**, không phải endpoint đã tồn tại.
