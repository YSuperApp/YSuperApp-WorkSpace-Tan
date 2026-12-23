# 03-003 — Tìm và chọn địa điểm

Ngày 23/12/2026. Trạng thái: **IN_PROGRESS**. Toàn dự án **13/47 DONE; 1 IN_PROGRESS; 1 BLOCKED; 32 TODO**.

## Backend đã tích hợp; Render hiện ON theo D-038

- Đồng bộ Tan với dev2032301, giữ PR #7 của Quyền (DriverBank/DriverWallet). Phần Customer thay đổi9 file; Program.cs thêm đúng một dòng AddCustomerPlaces đã được chủ dự án duyệt. Không sửa Driver, DbContext, migration, auth hay CORS.
- Commit c405797; [PR #8](https://github.com/YSuperApp/YMo-BE/pull/8) merge thành dev dcbecb70aaeb5e9a7dc1c470bda47ff724fc4781. Tan là nhánh lâu dài theo AGENTS.md, được giữ lại và fast-forward sau merge.
- POST /api/customer/places/autocomplete, /details, /reverse. Lookup công khai Guest/Customer đã được duyệt, default OFF. Key server dùng CustomerPlaces__ApiKey hoặc fallback Dispatch__GoogleRoutesApiKey; không chuyển key BE sang FE.
- Mặc định60 lượt/phút và200 lượt/ngày trên mỗi tiến trình, reset khi restart; không phải giới hạn chi phí cấp tài khoản hay giới hạn phân tán. Không retry; timeout6 giây gồm cả body, response tối đa128KiB, request metadata4KiB; HTTP client không log URL/key. Không lưu địa chỉ/tọa độ.
- Build Release0 warning/0 error;85 kiểm tra Places (provider fixture + HTTP localhost) và71 kiểm tra Customer auth/session PASS.
- Render sau merge: autocomplete hợp lệ trả503 PLACES_UNAVAILABLE, Cache-Control no-store,no-cache; reverse thiếu tọa độ trả400, no-store. Chứng minh endpoint đã có và vẫn tắt; không phải Google live PASS. GitHub không trả workflow/status check cho revision BE này.

## Frontend

- Commit dev5c15fb7a977dfec24e204051ae33d404ca06a961 đã push. Vercel deployment5jBQMihWKKAjV6qwEQYxwz9Xapiv đã Ready/Current đúng SHA và alias https://ymo-fe-user.vercel.app.
- Thêm client/decoder Places, debounce350ms, hủy yêu cầu cũ, chọn gợi ý bằng bàn phím hoặc chạm; billing session UUID riêng, không dùng làm token đăng nhập.
- Modal chỉnh hành trình tích hợp GPS và gợi ý. Tọa độ chỉ được giữ khi khớp nhãn đã chọn; sửa tay làm mất tọa độ cũ. Nếu reverse lỗi, người dùng có thể xác nhận dùng tọa độ đã lấy, không tạo tên địa chỉ/placeId giả. Dữ liệu hành trình ở bộ nhớ, không đưa vào URL/storage.
- SDK Web/native nhận hai điểm và căn khung nhìn. Web Embed vẫn chỉ hiển thị bản đồ, chưa plot/chọn tọa độ trực tiếp; UI nói rõ khi không thể hiển thị điểm. Không thêm route hoặc overlay giả lên iframe.
- Đã nối hai field và swap tọa độ trong HomeBookingCard ở working tree hiện tại bằng patch tập trung có kiểm tra thay đổi đồng thời. File Home thuộc bản giao diện đang được chủ dự án sửa, được giữ **unstaged và ngoài commit5c15fb7**; không tự phát hành Home/font/app.json. Handoff FE giải thích phần tích hợp này. Bản Vercel của commit5c15fb7 tích hợp qua modal booking; Home mới cần đi cùng commit UI của chủ dự án.
- Sửa lỗi SSR phát hiện khi kiểm thử: kết nối API chỉ khởi tạo lúc lookup, để thiếu cấu hình runtime không làm hỏng render/nhập tay.

## Kiểm chứng

- FE lint/typecheck PASS;27 Node/SSR checks PASS (8 Places,4 booking,6 maps,9 SSR).
- Checkout sạch5c15fb7 tại .tools/verify-user-places, không có Home/font đang sửa: lint/typecheck,27 checks và export Web/iOS/Android PASS. Native export không thay thế kiểm thử thiết bị.
- Browser fixture tại320/768/1440px PASS: gợi ý/bàn phím/chỉ một details request mỗi lần chọn, swap, sửa tay bỏ tọa độ cũ, GPS/reverse503 + xác nhận tọa độ. SDK fixture còn kiểm tra bounds hai điểm và chọn qua map click. Modal độc lập cũng PASS cả3 kích thước. Fixture không chứng minh Google thật.
- Hồi quy SDK/GPS5 tình huống (granted,denied,timeout,unavailable,network failure) và4 widths PASS; booking6 chế độ responsive/theme/manual/fare/console PASS.
- npm audit giữ16 advisory có sẵn (14high,2moderate), không có advisory expo-crypto; không tự nâng dependency hoặc audit fix.
- Evidence: [BE/Render](evidence/03-003/backend-dev.json), [browser API/GPS fixture](evidence/03-003/places-browser.json). Screenshot fixture phải đọc cùng nhãn mode, không dùng làm bằng chứng bản đồ thật.

## Blocker và bước tiếp

Google Places New từng trả403 PERMISSION_DENIED/ACCESS_DENIED. Geocoding sau khi chủ dự án thêm API vẫn HTTP200 nhưng provider REQUEST_DENIED,0 kết quả/địa chỉ/tọa độ. Phân loại sanitized SERVICE_OR_ORIGIN_NOT_ALLOWED không đủ kết luận nguyên nhân tài khoản/Billing. Không audit account/Cloud, không đổi key/restrictions. Trạng thái OFF ở checkpoint cũ được supersede bởi owner yêu cầu ON trong D-038; xem kết quả Render cuối báo cáo.

Chưa DONE: cần Google lookup thật thành công, chủ dự án cho bật module sau xác minh, kiểm thử end-to-end không fixture;03-002 còn SDK Web/native device gate. Vercel đã xác minh; giữ Home UI work riêng và tiếp tục live provider acceptance khi được unblock.

## Xác minh DEV cuối checkpoint

Vercel dashboard Ready/Current, branch dev, SHA5c15fb7; build1m27s. Public /booking trên390 và1440px PASS: HTTP200, Google Embed iframe thật hiện diện, modal định vị dùng tọa độ thiết bị mô phỏng, gọi Render thật trả503 với Access-Control-Allow-Origin đúng https://ymo-fe-user.vercel.app, xác nhận dùng tọa độ và lưu hành trình PASS. Không overflow/không lỗi runtime; địa chỉ không vào URL. Không intercept API trong bài kiểm tra này, không có Google Places success claim. [Bằng chứng DEV](evidence/03-003/fe-live-deployment.json).

- Chẩn đoán theo câu hỏi owner lúc2026-12-23T05:17:52Z: một reverse Geocoding request từ Windows local trả REQUEST_DENIED, thông báo Google “This IP, site or mobile application is not authorized to use this API key”; nguồn gọi hiện tại không được key cho phép. Phản hồi ghi request IP và empty referer; bằng chứng đã che IP/key. Chưa xác định loại restriction cụ thể (IP/site/mobile), chưa kiểm thử provider từ Render do CustomerPlaces vẫn OFF theo duyệt. Không suy ra Driver lỗi hoặc Billing lỗi. Phân biệt local-origin denial với Render disabled503. Không thay key/restrictions/account hay bật module. Evidence reports/evidence/03-003/geocoding-denial-detail.json.

- 23/12 owner yêu cầu bật Places trên Render, supersedes trạng thái OFF của D-037. Render Free không hỗ trợ Shell. Thêm CustomerPlaces__Enabled=true và CustomerPlaces__ApiKey dùng lại key BE.env đã được duyệt, không sửa key/config Driver; giữ guard60/phút và200/ngày mỗi tiến trình. Deployment dep-dclm4luc6qcc73dpuieg Live. Hai yêu cầu qua Render thật (reverse/autocomplete) vẫn503 PLACES_UNAVAILABLE; chưa kết luận Google reason từ503. Evidence render-enabled-places.json. Bổ sung log nội bộ enum an toàn,102 checks/Release0 warnings PASS; PR9 đang review/merge, không thay public error hay limits.

## Render enabled — nguyên nhân provider đã xác minh

Owner đã yêu cầu bật Places. Đã thêm CustomerPlaces__Enabled=true và CustomerPlaces__ApiKey tái sử dụng key BE được phép, giữ giới hạn60/phút,200/ngày mỗi tiến trình và không đổi Driver. Cấu hình deploy dep-dclm4luc6qcc73dpuieg Live.

PR #9 https://github.com/YSuperApp/YMo-BE/pull/9 đã merge dev85bd98f; Render dep-dclm72dbedkc73a9skvg Live đúng SHA.102 Places/log-privacy checks +71 auth regression PASS, Release0 warnings/errors. Log chỉ operation/category/status whitelist, không provider message/metadata/key/IP/URL/tọa độ/địa chỉ.

Gọi từ Render thật xác nhận Geocoding: BILLING_REQUIRED, upstream HTTP200; autocomplete: UPSTREAM_REJECTED, upstream HTTP403 (chưa xác định chi tiết). Cả hai API client vẫn nhận503 PLACES_UNAVAILABLE theo hợp đồng. Đây là bằng chứng Billing requirement của Geocoding trên project key đang dùng, không phải khẳng định tài khoản nào CLOSED hoặc kết luận Places403 cùng nguyên nhân. Không audit Google account, không bật Billing/thanh toán/upgrade, không đổi key/restrictions. Places giữ ON theo yêu cầu mới. Tổng4 Google requests trong lần bật và chẩn đoán, không retry.

Bằng chứng: reports/evidence/03-003/render-enabled-diagnosis.json và render-diagnostic-places.json.03-003 vẫn IN_PROGRESS;13/47 DONE. Cần chủ key xử lý Billing của đúng project trước khi nghiệm thu lookup thật, đồng thời xác minh riêng quyền Places API(New) nếu403 còn tồn tại.

- Owner làm rõ Dispatch__GoogleRoutesApiKey trước đó chưa có trên Render và vừa thêm. Lần thử BILLING_REQUIRED cũ dùng CustomerPlaces__ApiKey do agent sao chép từ BE.env, không phải biến Dispatch Render mới của owner. Đã nhận thiếu sót khi giải thích nguồn key. Xác nhận tên biến Dispatch hiện diện, xóa riêng CustomerPlaces__ApiKey do agent tạo để dùng fallback Dispatch theo Helpers/CustomerPlaces.cs; không đọc/xuất key Render, không sửa biến Dispatch hay Driver. CustomerPlaces__Enabled vẫn true, giới hạn không đổi. Config deploy dep-dclms8flot8c73fr7rq0 đang build; cần kết quả mới trước khi kết luận Billing cho key Dispatch Render.

## Xác minh lại đúng key Dispatch của owner

Owner lưu ý Dispatch__GoogleRoutesApiKey chưa có trên Render trong lần kiểm tra trước. Agent đã dùng CustomerPlaces__ApiKey sao chép từ BE.env, chưa giải thích đủ rõ thứ tự ưu tiên. Đã nhận thiếu sót này; kết quả cũ không tự áp dụng cho biến Dispatch mới.

Đã xóa riêng CustomerPlaces__ApiKey do agent tạo, giữ CustomerPlaces__Enabled=true, không sửa biến Dispatch__GoogleRoutesApiKey do owner vừa thêm. Render dep-dclms8flot8c73fr7rq0 Live, source85bd98f. Kiểm tra tên biến trên dashboard xác nhận Dispatch hiện diện, Customer override vắng mặt; không đọc/xuất giá trị key Render. Places dùng fallback Dispatch theo Helpers/CustomerPlaces.cs.

Hai request mới lúc2026-12-23T06:48:10Z từ Render: reverse client503/upstream200 Category=BILLING_REQUIRED; autocomplete client503/upstream403 Category=UPSTREAM_REJECTED. Đây mới là bằng chứng áp dụng cho Dispatch key của owner trên Render. Cần chủ key xử lý Billing của đúng project; không kết luận tài khoản nào CLOSED hoặc Places403 cùng nguyên nhân. Giữ enabled theo owner, không đổi Google/Billing/restrictions/limits, không retry. Evidence reports/evidence/03-003/render-dispatch-diagnosis.json và render-dispatch-key.json.13/47 DONE,03-003 IN_PROGRESS.

- Retry theo yêu cầu owner lúc 2026-12-23T07:13:55.925Z: gọi qua Render hiện tại, reverse và autocomplete đều503 PLACES_UNAVAILABLE, không có địa chỉ/tọa độ/gợi ý. Log runtime mới nhất vẫn reverse BILLING_REQUIRED/upstream200 và autocomplete UPSTREAM_REJECTED/upstream403. Không đổi cấu hình/key/Billing, không retry tự động; không kiểm tra deployment SHA trong lượt endpoint-only này. Evidence reports/evidence/03-003/render-retry-2026-12-23T07-13-55-912Z.json.13/47 DONE;03-003 IN_PROGRESS.
