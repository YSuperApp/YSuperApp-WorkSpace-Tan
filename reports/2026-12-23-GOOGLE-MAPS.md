#03-001 /03-002 — Google Maps and foreground location

> CURRENT: Google Maps is visibly LIVE on https://ymo-fe-user.vercel.app/booking via the official Google Share/Embed renderer. Commit01ea0a2 Vercel success and real public browser check PASS (five widths, Google/Terms attribution, manual edit, no app key request/runtime error). Full03-002 is not DONE: programmatic Web points/GPS/route and native device acceptance remain separate incomplete gates. Earlier SDK/Billing investigations below are historical and do not invalidate this Embed result.

> CORRECTION: Owner clarified the replacement key belongs to another person, was approved by its responsible maintainer, and works in Driver. The observed CLOSED YMo-Demo-Map account has not been linked to this current key; the previous root-cause attribution is retracted. Owner requested no further account/Billing/permission investigation. Preserve the supplied key; current Web failure cause remains unconfirmed.

Ngày23/12/2026. FE dev local commit cf46a1b.03-001 DONE về nghiên cứu/chốt provider;03-002 BLOCKED ở real Google Billing và native smoke. Chưa push/deploy checkpoint. [Evidence](2026-12-23-GOOGLE-MAPS-evidence.json).

## Thay đổi

Google Maps được chủ dự án chọn, đã cung cấp ba client keys; BE Routes key reuse được phép nhưng BE/Driver không bị sửa. Hoàn tất03-001 dựa trên so sánh chính thức VN/pricing/quota/terms, SDK58 docs, quyết định owner D-032/D-033, platform key separation và config/bundle verification; không coi native bundle là device UAT. Nghiệm thu hiển thị/permission trên thiết bị thuộc03-002 và Phase11. [Provider research](2026-12-22-MAP-PROVIDER-SPIKE.md).

BookingMap thay ảnh minh họa bằng adapter Web/native trong cùng khung; không sửa bố cục trang, giá, địa chỉ hoặc nghiệp vụ chuyến. Web dùng JS API singleton có timeout, CSP nonce, auth/network fallback và không retry tự động. Native dùng react-native-maps với PROVIDER_GOOGLE ở cả Android/iOS; iOS Expo Go không được dùng thay custom Google development build. Renderer không suy tuyến từ chuỗi địa chỉ.

Nút vị trí mới xin foreground khi bấm, timeout UI15s, validate tọa độ, marker chỉ lưu trong component. Không background subscription, gửi BE, đổi pickup, lưu coordinates hoặc geocode tự động. Người dùng vẫn sửa địa chỉ khi map/quyền vị trí lỗi. Chọn marker không tự thành điểm đón.

Thêm expo-location đúng SDK58 và native foreground-only config. Client keys ở .env.local ignored; template và dynamic config không chứa giá trị key. app.json owner IDs com.ymo.user và .claude/settings.json deletion giữ nguyên/không commit. Snapshot hash app.json trước/sau không đổi.16 files agent-owned trong commit; secret scan PASS.

## Kiểm chứng

- Typecheck/lint PASS;19 Node checks (map model/loader, Booking, SSR/deep-link/404/HEAD) PASS.
- Fixture browser PASS: granted/denied/timeout/unavailable/network failure, marker selection, manual address edit, unchanged draft và320/768/1024/1440 widths. Có16 named checks trong evidence; không gọi Google thật ở fixture suite.
- Existing Booking browser regression6 sizes/schemes PASS, SDK được intercept để tránh phí và phụ thuộc provider. Ảnh fixture chỉ kiểm bố cục; không dùng làm bằng chứng map thật.
- Final Web export + Android/iOS Hermes bundles PASS; chưa có APK/IPA/EAS/device map/permission UAT. Web client artifact không chứa giá trị Android/iOS key trong kiểm tra đã chạy; không dump resolved config có key vào logs.
- Audit inherited14 high/2 moderate vẫn tracked11-001, không claim đã giải quyết hoặc release-ready.

## Blocker thực tế

Ba lượt browser chẩn đoán có giới hạn, mỗi lượt yêu cầu SDK một lần. Lượt đầu dừng do race ở harness readiness; sửa wait rồi các lượt sau cho thấy SDK/scripts HTTP200 nhưng Permission Denied, không có map render PASS. Chỉ sử dụng một browser context/page mỗi lượt, không mở thêm tab trong cửa sổ user.

Kiểm tra read-only tab Google Cloud hiện có: Web key allowlist Maps JavaScript + Places New; Maps JavaScript API đã bật. Mở trang Maps API dẫn tới Create a billing account cho ymo-development. Không điền/xác nhận form Billing, đổi quota/key restriction hay lộ key. Tạm dừng kiểm thử thật, hỏi owner có muốn tự liên kết Billing hay giữ chưa Billing. Không giả định key tạo thành công nghĩa là Maps đã được cấp quyền sử dụng.

Cần verify referrer restrictions Web, package+SHA1 Android, bundleID iOS và quota/account thực trước deploy/native UAT; chỉ bảng inventory chưa chứng minh đầy đủ các app restrictions. Không đổi key BE Driver để sửa lỗi FE.

Tiếp theo: owner xử lý Billing nếu chấp nhận, rồi explicit live smoke; giữ03-002 BLOCKED đến khi có bằng chứng.03-003 (search) đã hết phụ thuộc nghiên cứu provider03-001, có thể làm phần contract/client độc lập nhưng live Places vẫn phụ thuộc project readiness và BE key đúng API scope. Không tự sửa Program/shared registration chưa phối hợp.

## Retry theo yêu cầu chủ dự án

Đã thử lại: lần đầu SDK trả Permission Denied, đồng thời có lỗi500 local. Lượt chẩn đoán kế tiếp xác định /booking trả500 trước khi tải SDK. Log Metro chỉ ra source home đang chỉnh ở cửa sổ khác tham chiếu assets/home/hero-wave.svg chưa có; giữ nguyên UI, không sửa/ghi đè asset hoặc source đó.

Để loại cache Metro và lỗi UI, chạy một probe HTML chỉ giữ trong bộ nhớ, cùng origin http://localhost:8086, đọc key hiện tại trực tiếp từ file private, không lưu/in giá trị. Probe gửi đúng1 SDK request và nhận gm_authFailure / Permission Denied. Vì vậy key/dự án Google vẫn bị từ chối độc lập với lỗi500 giao diện. Chưa xác nhận lại trạng thái liên kết Billing hiện tại; màn hình Create a billing account ở kiểm tra trước là evidence lịch sử. Cần kiểm tra Billing/API/application restrictions trên tài khoản Google của chủ dự án; không tự sửa Billing hoặc tăng quota.

Đã bổ sung harness live kiểm tra key-match chỉ trong bộ nhớ và phân biệt mã HTTP localhost, không ghi request query/key; syntax/lint/diff được kiểm tra riêng.03-002 vẫn BLOCKED;13/47 DONE, không push/deploy hoặc đánh live PASS.

## Thử lại sau khi owner đổi key

Đọc trực tiếp EXPO_PUBLIC_GOOGLE_MAPS_WEB_API_KEY hiện tại từ FE .env.local vào bộ nhớ và chạy probe độc lập cùng origin localhost8086. Đúng1 SDK request; Google gọi gm_authFailure, console Permission Denied; kết quả BLOCKED. Không đi qua cache Metro hoặc bản build cũ, không ghi giá trị key/query. Không thử tiếp trong ứng dụng vì SDK độc lập đã từ chối key/dự án. Chưa kiểm tra lại Billing/restrictions hiệu lực, không khẳng định key mới sai định dạng hoặc gán chắc nguyên nhân mới; Cloud settings không bị thay đổi.

## Đã xác nhận nguyên nhân Permission Denied — Billing CLOSED

Kiểm tra read-only Google Cloud Billing của đúng dự án ymo-development xác nhận đã liên kết tài khoản YMo-Demo-Map. Đây không còn là tình trạng chưa liên kết Billing như lần kiểm tra ban đầu. Trang Account management hiển thị account CLOSED và thông báo cần mở lại để tiếp tục dùng các project liên kết. Nút Reopen bị disable; tooltip nói account chưa ở trạng thái good standing. Không suy đoán lý do thanh toán/xác minh cụ thể, không mở chi tiết thẻ hoặc lưu billing account number.

Vì Billing đang đóng, tạo key mới không giải quyết quyền sử dụng map. Owner cần xử lý trạng thái tài khoản hoặc liên kết một Billing account đang hoạt động/đủ điều kiện. Agent chưa đổi liên kết, nhập payment data, mở lại account, nâng quota hoặc xác nhận điều khoản thanh toán. Đã cập nhật blocker03-002 từ nghi vấn Billing sang trạng thái CLOSED được xác nhận trực tiếp. Website restrictions và native smoke vẫn cần kiểm chứng sau khi dịch vụ có quyền hoạt động.

Log Expo owner cung cấp còn cho thấy hydration warning qua emitPendingHydrationWarnings/setupHMR, là vấn đề khác. Fresh headless check tại http://localhost:8081/ hiện HTTP200, không console/page error hoặc failed HTTP; console hiện tại của tab user cũng không có warning/error. Chưa tái hiện nên không sửa/suppress hydration hoặc claim đã fix. Không sửa layout Home/SafeArea/SDK từ stack wrapper.

## Owner clarification — causal attribution corrected

Key mới do người khác cung cấp, người phụ trách đã cấu hình/duyệt và Driver đã hiển thị map theo xác nhận của Tân. Tân yêu cầu không kiểm tra thêm. Dừng điều tra tài khoản/Billing/quyền của bên đó, không yêu cầu xác minh hoặc thay key.

Việc quan sát YMo-Demo-Map CLOSED là dữ kiện của tài khoản đã mở trong Console, không chứng minh đây là project/Billing của key hiện tại. Kết luận gán trực tiếp Permission Denied của key mới cho account đó là quá sớm và được rút lại. Giữ lịch sử quan sát nhưng không dùng nó làm root cause hoặc yêu cầu owner mở lại account đó. Chỉ các kết quả Web lỗi đã đo được còn có giá trị; nguyên nhân cụ thể của key hiện tại chưa xác định. Không claim Google Web/native live đã PASS từ xác nhận Driver hoạt động.

## Google map view now visible — official Share/Embed mode

User priority: get map visibly running. Implemented official Google Maps Share → Embed a map for the Web booking map, using the public city-viewport URL generated by Google UI. This is a Google map, not a screenshot/mock or claim that the supplied SDK key now authenticates. No further account/Billing/permission audits or key changes were made. Web defaults to embed; sdk remains an explicit opt-in, native stays on the existing Google SDK.

Real localhost8081 /booking browser check PASS: actual iframe map DOM rendered, Google/Terms attribution present,320/390/768/1024/1440 widths without overflow, manual address editing still works,0 app SDK-key requests and0 runtime errors. Google-owned iframe loads its own managed SDK internally (1 request observed), so total Google scripts are not incorrectly reported as zero. Screenshots inspected on desktop/mobile; added12px map bottom margin so the overlapping address card does not cover attribution.

Embed mode is a view integration: YMo cannot read map clicks/GPS/polyline through the cross-origin iframe. The API-only location button is hidden, keys retained and draft data is not sent into the frame. This does not meet the complete03-002 point-selection/GPS/native acceptance; keep the full task open. Choice/quote/trip/Driver code unchanged. [Official instructions](https://support.google.com/maps/answer/7101463?co=GENIE.Platform%3DDesktop&hl=en).

Typecheck/lint,19 Node/SSR checks, six fixture Booking layouts and final Web/iOS/Android bundle exports PASS. Original SDK renderer retained in map-canvas-sdk.web.tsx; specialized SDK harness now rejects Embed mode clearly, and new maps-embed-browser.cjs tests actual Embed. Keys absent from staged11-file diff; app.json/.claude and concurrent Home/font changes excluded. Commit01ea0a2 pushed dev after confirming origin/dev matched cb32069. Vercel pending3xpxoFoi1EmeR6UtLfQNeqrbKCVm; public deployment verification still pending at this checkpoint.

## DEV deployment verified

GitHub status for exact commit01ea0a2 reports Vercel success at deployment3xpxoFoi1EmeR6UtLfQNeqrbKCVm. Real browser check against public alias /booking PASS: actual Google map frame visible, Google/Terms retained,320–1440 widths, manual address editing,0 app SDK-key requests,0 runtime errors; iframe Google-managed SDK observed separately. No fixture used for this public test. Previous SDK key authorization is not claimed fixed; native runtime not claimed.13/47 DONE,03-002 remains partial with API/native gates.
