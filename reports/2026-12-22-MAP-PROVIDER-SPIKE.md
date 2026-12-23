# 03-001 — Map/search/routing provider spike

> CURRENT23/12: Google Cloud keys đã được cung cấp.03-001 DONE về nghiên cứu/chốt provider;03-002 đã có local renderer/GPS nhưng BLOCKED ở Google Billing và native device verification. Xem [checkpoint mới](2026-12-23-GOOGLE-MAPS.md). VIETMAP chỉ còn lịch sử, đã gỡ script/key.

Ngày: 22/12/2026. Trạng thái: BLOCKED ở quyết định provider/ngân sách; phần nghiên cứu tài liệu và đối chiếu source hoàn tất. Chưa chạy API có key, benchmark dữ liệu thực, native build hoặc nghiệm thu map trên thiết bị.

## Hiện trạng và phần tái sử dụng

- BE Tan; fetch xác nhận origin/dev vẫn 4a06966246e3d087e86f8cf6c2f54a470b603692 (merge Quyền PR#5). Không sửa source Driver/shared config; bin/obj đang dirty được giữ nguyên.
- Dispatch/GooglePickupRouting.cs đã gọi computeRouteMatrix, tối đa 20 origins đến một pickup; Motorcycle dùng TWO_WHEELER, ô tô DRIVE, TRAFFIC_AWARE. Tái sử dụng cho ETA điều phối ở Phase07; đây chưa phải map/search hoặc tuyến pickup → destination của User. Không viết lại Dispatch, không sửa cấu hình hoặc mượn key Driver đưa ra FE.
- FE dev HEAD/origin/dev 36f9a5f006ca86f34ac24b33736f36ad110ccb61. Expo58.1.4/RN0.88.2/React19.3; metadata Expo cài sẵn khuyến nghị react-native-maps1.29.11. Chưa có thư viện bản đồ/vị trí. Trong lúc nghiên cứu app.json, package.json, package-lock.json và assets/fonts xuất hiện thay đổi từ cửa sổ UI; giữ nguyên, không install/build/stage chúng.

## So sánh

| Phương án | Việt Nam / xe máy | Web, iOS, Android | Chi phí và điểm cần xác minh |
|---|---|---|---|
| Google Maps + Places New + Routes | TWO_WHEELER có VN trong danh sách chính thức; chất lượng POI/ngõ chưa benchmark | JS trên Web; react-native-maps, Google provider trên cả hai native | Tận dụng routing BE; cần billing, key giới hạn và quota theo SKU |
| VIETMAP thống nhất map/search/route | Tài liệu có dữ liệu VN và motorcycle | Web GL và SDK RN/Expo; cần development build | Công bố 60.000 transaction thử, không cần thẻ; chưa xác minh thời hạn/gia hạn và account entitlement; native Expo58 chưa build |
| Goong | Dịch vụ hướng VN; cần xác minh profile xe máy và chất lượng thực | Web có SDK; RN/Expo58 chưa kiểm chứng | Pricing hiện tại và FAQ cũ về miễn phí không thống nhất; không cam kết quota free |
| Mapbox | Search Box hiện liệt kê US/Canada/Europe; không đủ cơ sở chọn cho tìm POI VN | Có SDK Web/native nhưng chưa kiểm chứng RN58 trong repo | Chưa chọn nên chưa ước tính stack thay thế; không suy ra toàn bộ Mapbox không có bản đồ VN |
| OSM tự vận hành/managed | Cần engine/profile xe máy và dữ liệu POI được đánh giá | Có thể qua adapter, chưa chọn SDK | Dữ liệu mở không đồng nghĩa hạ tầng miễn phí; public Nominatim cấm autocomplete, không dùng thay search production |

Nguồn: [Google TWO_WHEELER coverage](https://developers.google.com/maps/documentation/routes/coverage-two-wheeled), [Expo58 map SDK](https://docs.expo.dev/versions/v58.0.0/sdk/map-view/), [VIETMAP overview](https://maps.vietmap.vn/docs/map-api/overview/), [VIETMAP Expo](https://maps.vietmap.vn/docs/sdk-mobile/react-native/expo-map/), [Goong pricing](https://goong.io/pricing-plans/), [Goong FAQ cũ](https://help.goong.io/kb/qa/question/nhung-cau-hoi-thuong-gap-trong-qua-trinh-tich-hop-goong-map-api/), [Mapbox Search Box coverage](https://docs.mapbox.com/api/search/search-box/#supported-geographies), [Nominatim policy](https://operations.osmfoundation.org/policies/nominatim/).

VIETMAP docs Expo còn ví dụ navigation5 và dependency cũ: không copy nguyên package list hoặc tự hạ phiên bản Expo/Router. Phải smoke development build tương thích trước khi cam kết native.

## Chi phí Google cần biết

Giá global USD, chưa thuế/chiết khấu; mỗi SKU có free cap riêng mỗi tháng. Không suy từ số HTTP requests sang số chuyến miễn phí.

| SKU | Free cap | Giá / 1.000 sau cap ở bậc đầu |
|---|---:|---:|
| Dynamic Maps Web | 10.000 | $7 |
| Maps SDK native | Unlimited | — |
| Autocomplete Requests | 10.000 | $2,83 |
| Compute Routes/Matrix Essentials (mỗi SKU) | 10.000 | $5 |
| Compute Routes/Matrix Pro (mỗi SKU) | 5.000 | $10 |
| Compute Routes/Matrix Enterprise (mỗi SKU) | 1.000 | $15 |

[Bảng giá chính thức](https://developers.google.com/maps/billing-and-pricing/pricing). Place Details/geocoding và field mask/session termination có thể phát sinh SKU riêng, chưa tính trong ví dụ.

TWO_WHEELER kích hoạt Enterprise; TRAFFIC_AWARE kích hoạt ít nhất Pro. Matrix tính origins × destinations; [quy tắc billing](https://developers.google.com/maps/documentation/routes/usage-and-billing).

Ví dụ minh họa, không phải dự báo hóa đơn: 20 tài xế ×1 pickup ×50 lần tìm =1.000 phần tử Enterprise. Với 100 lần tìm là2.000 phần tử, phần vượt1.000 có giá $15 ở bậc đầu, giả sử chưa có sử dụng khác/retry. Route khách và map/search tính riêng. Không giảm shortlist hoặc bỏ ETA để tiết kiệm khi chưa phối hợp Quyền.

VIETMAP công bố matrix n×m, search1 transaction, tile25=1 transaction. Free trial không được coi là quota gia hạn hằng tháng. [Cách quy đổi transaction](https://maps.vietmap.vn/docs/map-api/console/request-to-transaction/).

## Đề xuất có thể duyệt

Ưu tiên **Google làm stack thống nhất** cho User nếu chủ dự án chấp nhận billing/quota: gần cơ chế BE hiện có nhất, có profile xe máy VN và hướng triển khai SDK58 rõ. Chưa xác nhận đây là provider đã được chọn. Phương án dự phòng nếu chưa muốn billing là đánh giá VIETMAP bằng trial, với gate native compatibility và chất lượng dữ liệu; việc đổi routing Driver vẫn cần Quyền phối hợp riêng.

- MapCanvas.web và MapCanvas.native chỉ tách renderer; tọa độ, lựa chọn địa điểm và hợp đồng tuyến dùng chung. Route/hook/service tách UI; không tạo thêm trang thiết kế.
- Google routes hiển thị trên map phải dùng Google Map; native iOS không để mặc định Apple khi vẽ dữ liệu Google. Bảo đảm attribution, Terms/Privacy và chính sách lưu trữ trước triển khai. Không cache vô hạn raw Places/route/coordinates từ provider. [Routes policy](https://developers.google.com/maps/documentation/routes/policies).
- Key Web giới hạn exact DEV origin/API; key Android giới hạn package+SHA1, iOS theo bundle ID. Server key chỉ BE, API restriction riêng, không EXPO_PUBLIC hay response/log. Không tự đọc/in lại key đã có của Driver. Native IDs vẫn cần chốt D-013.
- Theo dõi usage/budget, quota API và giới hạn ứng dụng trước gọi trả phí. Budget alert không phải hard spending cap. Không coi project mới có free cap độc lập với usage Driver/account; cần kiểm tra account và entitlement thực. [Google cost controls](https://developers.google.com/maps/billing-and-pricing/manage-costs).

## Gate và bước tiếp

1. Chủ dự án xác nhận provider, ngân sách DEV và người quản lý credentials/quota; chưa bật billing/tạo tài khoản/nạp tiền.
2.03-002 triển khai renderer/GPS dưới quyền Tân, phối hợp file package/config đang được chỉnh ở cửa sổ UI.03-003 search qua BE, validate payload, debounce/cancellation;04-002 route authoritative. Không chạm gateway/DriverSession.
3. Khi có key hợp lệ: kiểm tra địa điểm công cộng ở TP.HCM/Hà Nội/Đà Nẵng/Cần Thơ, query có/không dấu, tên cũ/mới, pickup và destination khác nhau; xác minh vị trí bằng nguồn độc lập. Kiểm tra car/motorcycle routes khác profile, no-route/429/timeout và stale result. Không dùng địa chỉ cá nhân trong evidence public.
4. Web thật và Android/iOS development smoke phải có bằng chứng riêng; export bundle không được coi là native map/device UAT. Chỉ đóng03-001 khi D-009 chốt được provider và các giới hạn triển khai được chấp nhận; không báo DONE chỉ vì có bảng so sánh.

## Kiểm chứng đã thực hiện

- Fetch BE thành công, remote dev không đổi; đối chiếu GooglePickupRouting/DispatchOptions hiện có. FE HEAD và package metadata đọc trực tiếp, phát hiện concurrent edits và giữ nguyên.
- Tra cứu tài liệu chính thức nêu trên, phân biệt giá/công bố của vendor với kết quả thực nghiệm. Kiểm tra phép tính cost và liên kết Markdown local sau khi ghi tài liệu.
- Chỉ chỉnh report, DECISIONS, ROADMAP, PROGRESS, WORK-LOG trong workspace main. Không đổi source/dependency/config deployment; không chạy lại suite ứng dụng cho nghiên cứu docs-only, không claim provider/API/mobile PASS.

## 23/12/2026 — Ưu tiên thử không phát sinh phí

Chủ dự án: “ưu tiên thử cái nào chưa mất phí”. Xác nhận ràng buộc DEV: chưa cho phép chi phí; đề xuất bắt đầu đánh giá VIETMAP Trial, chưa xác nhận provider cuối cùng hoặc thay đổi Google ETA Driver.

Kiểm tra lại [Trial limits chính thức](https://maps.vietmap.vn/docs/map-api/console/usage-limitation/): search/routing có quyền dùng thử; phần lớn API giới hạn500/ngày, autocomplete200/phút không có daily cap riêng; Tile mặc định Off. Default Services key chỉ BE; public tile key riêng phía client. Trial không tự chỉnh limits; tài liệu yêu cầu nâng cấp/liên hệ để bật API đang Off. Không suy từ60.000 transactions quảng bá ra quyền render map miễn phí. Phải đối chiếu dashboard tài khoản thật; chưa có bằng chứng key/quota/Tile enabled cho tài khoản của dự án.

Phạm vi thử khả thi trước: search/reverse/place/route với quota thực được cấp, không nạp tiền, không nâng gói, không fallback sang API trả phí. Nếu Tile không được bật miễn phí thì ghi blocker map renderer; không lấy key demo công khai/nhúng map của vendor để lách quyền. [Hướng dẫn tạo tài khoản](https://maps.vietmap.vn/docs/map-api/console/register-api-key/) yêu cầu chủ tài khoản đăng ký/đăng nhập trực tiếp; không gửi credentials/key vào chat.

FE dev hiện332fb63, working tree sạch tại kiểm tra đầu phiên; thay đổi UI trước đã được commit bởi cửa sổ khác, giữ nguyên. Không sửa package/app/source, BE/Driver hoặc deploy. Chưa có live provider calls, native build hoặc UAT;03-001 vẫn BLOCKED ở credential/entitlement/native compatibility, không còn blocker hỏi ngân sách. Khi có tài khoản Trial, kiểm tra plan/quota/API status trước một lượt smoke có giới hạn.

## 23/12/2026 — Đã đăng ký; kiểm tra account thực

Đã kiểm tra tab VIETMAP Console hiện có, không tạo tab mới, không đổi settings hoặc nạp tiền. Trial có60.000 transactions, đã dùng0. Quota thực của tài khoản: Route/Reverse1.500/ngày,200/phút; Place1.500/ngày,100/phút; Autocomplete200/phút, không daily cap hiển thị. Khác500/ngày của tài liệu public: dùng quyền thực trên Console làm evidence của tài khoản, không sửa giả định cho tài khoản khác. Tile vẫn Off, chưa có quyền hiển thị map thật miễn phí. [Evidence đã loại secrets/PII](2026-12-23-VIETMAP-TRIAL-evidence.json).

Đã bổ sung BE Tan: scripts/verification/vietmap-trial-smoke.cjs, script Node riêng cho spike, không gắn Program/DI/public API. File cấu hình riêng .local/vietmap-trial.env đã tạo với Services key rỗng, được git check-ignore xác nhận. Không lấy key từ browser sang tool; chủ tài khoản điền trực tiếp file riêng, không gửi chat. Không sửa .env Customer hiện có.

Lệnh chuẩn bị: node scripts/verification/vietmap-trial-smoke.cjs --self-test; node --check scripts/verification/vietmap-trial-smoke.cjs đều PASS. Self-test kiểm tra config fail-closed, profile motorcycle riêng car, không nhận bike, decode sai/thiếu geometry, bounded JSON body, không render raw payload/key, HTTP429 dừng và không retry. Không cần npm package mới hoặc build ASP.NET cho script chưa nối runtime.

Khi Services key được chủ tài khoản lưu: node scripts/verification/vietmap-trial-smoke.cjs --live. Tối đa3 calls (autocomplete địa điểm công cộng, route car, route motorcycle), endpoint cố định HTTPS, không redirects/retries/fallback;15 giây/request và tối đa1MiB response. Chỉ in status/count/distance/time/geometry count, không URL/key/raw body. Dừng nếu lỗi; đây là kiểm tra hợp đồng API, không khẳng định chất lượng dữ liệu/ETA hoặc route hai profile phải khác nhau. Chưa chạy live vì key chưa được cung cấp qua kênh riêng.

03-001 còn BLOCKED ở Services provisioning/Tile entitlement/native compatibility. Lượt thử miễn phí được chủ dự án cho phép; không xin lại ngân sách.03-002 map cần quyền Tile,03-003 production endpoint vẫn chờ provider/service contract được chốt, không mở public API hoặc đổi Driver để vượt blocker.

## 23/12/2026 — Live services smoke PASS

Chủ tài khoản đã lưu Services key vào file ignored. Lần chạy đầu dừng local trước HTTP vì parser ban đầu chưa hỗ trợ key có dấu nháy; sửa parser chấp nhận cặp nháy đơn/kép khớp, thêm regression (nháy thiếu bị loại). Không sửa file key của chủ tài khoản. Offline self-test và Node syntax PASS sau sửa.

Lần chạy tiếp: đúng3 provider calls, không retry. Autocomplete trả7 suggestions hợp lệ; route car705,7m/115.927ms/12 geometry points; route motorcycle679,7m/151.446ms/11 geometry points. [Live evidence đã loại secrets](2026-12-23-VIETMAP-TRIAL-evidence.json). Dữ liệu là kết quả quan sát của một fixture công cộng, không khẳng định ETA chính xác hoặc độ phủ toàn quốc. Balance60.000 ở evidence là snapshot trước smoke, không phải balance sau3 calls.

Gỡ blocker Services credential và xác minh được search/route v4 dùng key Trial thật. Còn blocker: Tile Off (chưa có quyền map rendering miễn phí) và Expo58 native compatibility chưa kiểm chứng;03-001 chưa DONE. Không thay Driver Google ETA, không cấu hình Render/Vercel hay sửa FE. Bước tiếp: kiểm tra có thể bật Tile miễn phí trên chính Trial; nếu vendor bắt nâng gói thì dừng nhánh đó theo D-031, tiếp tục phần services độc lập trong phạm vi hợp đồng được chốt. Không gửi liên hệ vendor khi chưa được chủ dự án chỉ đạo.

## 23/12/2026 — Google selected; VIETMAP removed

D-032 thay thế đề xuất trial trước: Google Maps/Places/Routes cho User; không cấu hình Google billing hoặc dùng key Driver khi chưa được phép. Đã xác nhận hai file do agent tạo chưa được Git theo dõi rồi xóa đúng scripts/verification/vietmap-trial-smoke.cjs và .local/vietmap-trial.env. Không có dependency hoặc runtime VIETMAP nào trong FE/BE cần gỡ; report/evidence lịch sử giữ lại, không coi là implementation còn hoạt động.

Google hiện công bố [Maps Demo Key](https://developers.google.com/maps/billing-and-pricing/demo-key-setup): dành cho tài khoản Google cá nhân đủ điều kiện, prototype, không cần nhập billing;100 requests/ngày/API được hỗ trợ, hết quota thì dừng. Có Maps JavaScript/Places New/Compute Routes; danh sách không bao gồm Maps SDK native hay Compute Route Matrix, nên không suy ra đây là key cho toàn bộ Web/iOS/Android hoặc thay thế key Dispatch. Native cần xác minh cấu hình/credentials riêng tại phần tương ứng. Không biến prototype thành production hoặc nhúng WebView chỉ để né giới hạn.

Đã tạo template rỗng riêng .local/google-maps-dev.env với GOOGLE_MAPS_DEMO_KEY=, được Git bỏ qua. Chủ tài khoản lấy key trực tiếp và lưu ở đây, không gửi vào chat. Chưa gọi Google bằng key thật, chưa tích hợp Google Map renderer hay deploy. FE dev332fb63 được giữ nguyên; mock BookingMap thuộc cửa sổ UI chưa bị thay.03-001 còn BLOCKED vì credentials/eligibility và platform smoke, không còn chờ Tilemap VIETMAP.

## 23/12/2026 — Standard Google Cloud platform key configuration

Tân đã tạo keys Web/Android/iOS và cho phép tận dụng server Routes key của BE. Hướng Demo Key trước không còn là yêu cầu hiện hành. BE chỉ đọc tên biến, xác nhận Dispatch__GoogleRoutesApiKey và LocalEnvironment.Load hiện có; không copy key sang FE hoặc sửa restrictions/key/config Driver. Key Routes không tự có quyền Places New. Chưa kiểm chứng quota/billing thực, không gọi API Google trả phí.

FE dev332fb63, app.json đang có owner edits thêm com.ymo.user cho cả hai native platform; .claude/settings.json đang bị xóa bởi cửa sổ khác, giữ nguyên cả hai. Đã thêm .env.local private/template ba platform keys, app.config.ts đọc native keys vào SDK config plugin, cài react-native-maps1.29.11 bằng expo install. Không nối renderer/UI trong checkpoint này. Hướng dẫn tại YMo-FE-User/docs/GOOGLE-MAPS-CONFIG.md; Web variable cho bước03-002, native key đổi cần rebuild, cloud builders cần vars riêng không mặc định có local file.

Verification: synthetic empty/dual/iOS-only/required-config checks và Expo CLI config/plugin resolution PASS; byte hash app.json trước/sau giữ nguyên. Typecheck ban đầu phát hiện Expo ConfigContext.config có name/slug optional; thêm guard cấu hình bắt buộc, sau sửa typecheck/lint/web export PASS. Git ignore .env.local và diff whitespace PASS. Không claim Google map runtime/native/DEV deployment đã đạt.

Audit16 findings (14 high/2 moderate/0 critical) thuộc toolchain Expo/plist/minimatch/xcode và icon package trước đó; các root packages tồn tại trong lockfile HEAD, maps chỉ thêm react-native-maps/@types/geojson, chưa có advisory cho hai package mới. Không tự audit fix gây thay đổi ngoài scope; theo dõi11-001 trước release/native builds.03-001 vẫn BLOCKED ở client key provisioning, restriction/quota và platform smoke.
