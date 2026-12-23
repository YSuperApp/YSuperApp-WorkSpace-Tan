# FE Home — push và kiểm tra trực tiếp Vercel

23/12/2026. Theo yêu cầu chủ dự án: push bản hiện tại và kiểm tra https://ymo-fe-user.vercel.app/.

## Đã phát hành

- FE nhánh dev: commit0e6e1e60918d07a37404681e323853b5ef890e7d, push sau fetch và xác nhận remote không có commit mới. Remote dev được kiểm tra lại đúng SHA sau phát hành; working tree sạch tại lúc kiểm tra cuối.
-29 file gồm Home tách component, font Be Vietnam Pro và OFL, header/navigation/tokens/style hiện tại, native IDs com.ymo.user, ignore cho Vercel, handoff và browser tests. HomeBookingCard đi cùng binding Places/GPS, xóa tọa độ cũ khi sửa tay, swap cả nhãn và tọa độ. Không viết lại thiết kế.
- Không đưa.env, secrets, node_modules/dist hay cấu hình .claude vào commit. Key-pattern/scope scan và git diff --check PASS. Không sửa BE/Driver/Google settings trong lần phát hành này.
- Vercel deployment3bEVEU9Uarkb6gn2nUn3DVvPhC7n Ready/Current đúng SHA và alias công khai; GitHub Vercel status SUCCESS.

## Kiểm chứng

- Lint/typecheck/Web export PASS.30 kiểm tra Node PASS:8 Places,4 booking,6 maps,3 design-system,9 SSR.
- npm audit16 advisory baseline (14high,2moderate), không dependency change hoặc tự audit fix.
- Browser trực tiếp trên public alias ở320/390/768/1024/1440px: HTTP200, heading/combobox địa điểm hiện diện, assets/font tải, không tràn ngang,0 application runtime errors. Đã xem screenshot desktop/mobile.
-390px gọi Render thật: autocomplete503 với0 suggestions, thông báo lỗi gợi ý hiển thị đúng. Reverse503, xác nhận dùng tọa độ GPS rồi nhập điểm đến bằng tay và chuyển /booking PASS; dữ liệu không vào URL, Google Embed iframe hiện diện. API CORS trả đúng origin Vercel. GPS là vị trí thiết bị mô phỏng của browser, không phải kiểm thử thiết bị thật.
- Không mock API hoặc bản đồ trong kiểm tra này. Không coi fallback PASS là Google lookup PASS.
- Lượt browser đầu hết hạn chờ response20 giây; kiểm tra riêng Render health200 trong559ms/CORS đúng, chẩn đoán tiếp thấy request tới đúng host và503. Lượt chạy đầy đủ sau đó PASS. Nguyên nhân timeout ban đầu chưa được xác lập; không claim đã sửa lỗi độ trễ.

## Giới hạn

Push/deploy/kiểm tra website đã hoàn tất.03-003 vẫn IN_PROGRESS,13/47 DONE: tìm địa điểm thật chưa qua, Geocoding Billing requirement và Places upstream403 đã ghi tại checkpoint BE gần nhất. Web Embed chưa plot được hai điểm; native device UAT còn thiếu. Không bật Billing hoặc đổi key để làm bài kiểm tra pass.

Bằng chứng: [live verification](evidence/03-003/home-publication/live-verification.json), [mobile](evidence/03-003/home-publication/home-390.png), [desktop](evidence/03-003/home-publication/home-1440.png), [booking](evidence/03-003/home-publication/booking-390.png).

- Bản đồ Google thật cũng đã kiểm tra riêng sau khi tải xong: gm-style visible, Google attribution và Terms visible, không mock, đúng public alias/commit0e6e1e6. Lần đọc đầu ngay lúc khởi tạo chưa có attribution nên không coi là lỗi map; đợi Terms rồi kiểm tra lại PASS. Ảnh booking-390.png là bước chuyển trang lúc map đang tải; ảnh hoàn chỉnh google-map-loaded-390.png và live-google-map.json mới là bằng chứng map rendered.
