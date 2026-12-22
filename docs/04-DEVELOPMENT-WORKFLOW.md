# 04 — Git, triển khai, kiểm thử

## Kiểm tra đầu mỗi phiên
Nếu Codex chạy trong workspace riêng, dùng các checkout BE/FE vật lý đã có; xác minh đường dẫn, remote, nhánh, git status và HEAD. Nếu chưa có, clone vào thư mục làm việc riêng (không commit lồng repo vào workspace). Không ghi lên bản khác chỉ vì giống tên.

    git status --short --branch
    git remote -v
    git fetch origin
    git branch --show-current

Với BE, xem origin/dev, origin/Tan và thay đổi Quyen liên quan (read-only). Chuyển/checkout Tan chỉ khi an toàn, đồng bộ thay đổi dev bằng merge phù hợp không force/reset/history rewrite. Nếu checkout đang dirty do user hay người khác, giữ nguyên, báo blocker nếu không thể tránh.

## Backend Tan → dev
1. Khảo sát diff/contract và phạm vi sở hữu; đọc README và local instructions.
2. Viết task trong Tan. Ưu tiên file customer/booking mới; edit shared file tối thiểu.
3. Chạy dotnet restore / dotnet build --no-restore, test nếu có, tạo test phù hợp; migration verify với DB test và checkpoint, không chạy migration trên production.
4. Kiểm tra git diff, git diff origin/dev...HEAD, không gửi file build artifacts. Verify thay đổi driver/admin không bị regression.
5. Push Tan (không force), tạo PR base dev, head Tan; review CI, diff, shared contracts. Merge theo quyền/rules được giao nếu đạt, không tự merge main. Khi conflict, không tự chọn một phía bỏ code.
6. Kiểm tra Render DEV từ nhánh dev: /health, deploy commit/version thực tế, endpoint contract/Swagger nếu được bật; positive/negative, CORS origin FE, real-time. Không dựa vào HTTP 200 root để khẳng định mọi endpoint OK.

## Frontend dev → Vercel
- Làm trực tiếp dev; giữ nguyên AGENTS của FE, kiểm tra package versions và versioned Expo docs trước dùng API.
- npm ci, npx expo-doctor, npx tsc --noEmit, npm run lint (npx expo lint nếu cần), npx expo export --platform web; chạy unit/e2e phù hợp; không giả định đã pass nếu môi trường không có dependency.
- Nếu có native module mới, dùng development build phù hợp, không giả định Expo Go chạy được.
- Push dev chỉ khi kiểm tra pass hoặc có blocker được ghi rõ không đưa code lỗi lên deploy; kiểm tra Vercel đúng branch + commit, deep link hard refresh, mobile/desktop, console/network và FE→BE, CORS, session, map permissions, SignalR reconnect.
- Chưa tự đổi production main, domain hoặc deploy settings. Những bản preview/dev không dùng thông tin khách hàng thật.

## Kiểm thử
- Unit: tính toán/validate state/UI states/adapter + domain services, ownership, quote expiry, idempotency.
- BE integration: auth missing/sai role/sai owner/expired, invalid inputs; quote/booking, assignment concurrency/driver eligibility, cancel/rating, payment replay/status; driver/admin regression.
- Web E2E: happy path theo từng lát cắt, mobile + desktop, GPS denied/mất mạng, hard refresh, duplicate click, session expiry và restore. Có bằng chứng runner/screenshot/log đã loại PII.
- Mobile: development build Android/iOS, safe-area/keyboard/GPS/app resume/reconnect/background/permission, parity nghiệp vụ với web. Emulator không thay thế toàn bộ test thiết bị thật.
- Full UAT 3 platform + phối hợp Driver thực tế. Không tuyên bố E2E thật nếu mock dispatch/map/payment.
- Release native: EAS Build/Submit, package identifiers, signing, tester accounts, privacy texts/data safety/permissions, app icon/splash; Apple/Google account và review chưa có xác nhận. Cần auth thật/có khả năng review phù hợp trước phát hành công khai.

## Definition of Done
- Đúng acceptance từng task, review diff phạm vi, lint/typecheck/build/tests phù hợp thực sự đạt.
- Nếu yêu cầu DEV: deploy target đúng SHA, smoke/integration trên Render/Vercel có bằng chứng.
- Task lõi chưa hoàn thành nếu thiếu contract, test hoặc bị phụ thuộc ngoài scope. BLOCKED/PARTIAL/IN_PROGRESS thay vì DONE.
- WORK-LOG ghi repo/branch, commit/PR, lệnh và exit code/kết quả, endpoint/màn hình kiểm tra, bug/blocker và next action. Cập nhật ROADMAP và PROGRESS.
- Không bịa số test pass, thời lượng hoặc tỷ lệ. Khi báo ETA, phân biệt ước lượng và blocker; không hứa thời gian khi chưa có dữ liệu.

## Môi trường
| Môi trường | URL / phân phối | Nhánh |
|---|---|---|
| BE DEV | https://ymo-be-devt.onrender.com/ | dev (sau PR Tan → dev) |
| FE DEV | https://ymo-fe-user.vercel.app/ | dev |
| Mobile preview | EAS development/preview build; chưa cấu hình | dev commit kiểm thử |
| Production | Chưa được giao triển khai | main, chỉ khi được duyệt |

Secret config phải đặt trong environment variables / service settings, public FE variables chỉ cấu hình công khai, không chứa private key. Cấu hình map key hạn chế origin/bundle; dev auth mặc định tắt. Không commit .env hay dữ liệu thật.
