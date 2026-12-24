# Phase05 follow-up — Bảng giá v2 (24/12/2026)

Owner yêu cầu điều chỉnh theo đề xuất phù hợp nhất và nhập dữ liệu bảng giá DEV. D-047 thay bảng giá D-045, không thay cấu trúc dịch vụ Driver hay scope Phase06.

| Loại xe | 0–5 km | 5–15 km | Trên 15 km | Tối thiểu 2 km |
|---|---:|---:|---:|---:|
| Xe máy | 6.000 | 5.500 | 5.000 | 12.000 |
| Ô tô 4 chỗ | 14.000 | 12.000 | 10.000 | 28.000 |
| Ô tô 7 chỗ | 16.000 | 14.000 | 12.000 | 32.000 |

VND/km, cột cuối VND/chuyến. Lũy tiến theo từng phần, tối thiểu khoảng cách tính cước 2 km, không áp cả chặng theo bậc cuối. Bike không tăng đột ngột sau mốc 5km; car 7 tách giá chuyên biệt; chuyến dài giảm dần, chuyến rất ngắn được bảo đảm cước tối thiểu. Tham chiếu cấu trúc giá công khai Grab HCMC (https://www.grab.com/vn/blog/bang-thong-tin-cac-dich-vu-tren-ung-dung-grab/), không khẳng định YMo có lợi nhuận hoặc giá sau thuế/phí tương đương. Chưa có số liệu chi phí vận hành, chưa tính phí đỗ/cầu đường/chờ/giờ cao điểm/commission/promo, cần rà soát theo dữ liệu pilot trước production.

| Hành trình | Xe máy | Ô tô 4 | Ô tô 7 |
|---:|---:|---:|---:|
| 1km | 12.000 | 28.000 | 32.000 |
| 5km | 30.000 | 70.000 | 80.000 |
| 10km | 57.500 | 130.000 | 150.000 |
| 15km | 85.000 | 190.000 | 220.000 |
| 20km | 110.000 | 240.000 | 280.000 |

## Source & migration
- FE dev dc1eb9f1617899538861736c0a84869d0c8a4d44, exact tree a8c32d6993f010e8db6d3ef4d4a87e2df0be5c7b; [Vercel](https://vercel.com/tdrake11s-projects/ymo-fe-user/CepiiQn1vdfziduqrQL982CXoUKJ) SUCCESS trước BE, phân biệt Car4/Car7, metadata min optional tương thích BE cũ. No client price authority.
- BE Tan 7cc1308c0677443db7cf002e012ad152cea5c0d4, tree b04546e85b966d834c9101ffd66fdc6e1b3b77f2, [PR#13](https://github.com/YSuperApp/YMo-BE/pull/13) merged dev 67e5b6a7f723e26d71e1a890b83df9bc4c182506, Tan synchronized by FF. DB migration 20261224031000_CustomerFareSeatTiers scopes only FareRateTiers; preserve existing legacy rows, class-specific continuity and uniqueness. No Driver enum/schema/logic, no changes main/Quyen, keys/Billing, payment, Trip.
- DEV explicit temporary config CustomerFareRates__InitializeDev=true; startup gated Development + operator flag, reject unrelated pending migrations, exact empty/v1 → insert 9 v2 active rows transactionally with existing advisory lock, v1 rows inactive not deleted, exact v2 no-op, unknown data refuses. Read quote path stays read-only. New tariff version rejects old tokens; production requires reviewed migration/active rate setup/persistent DataProtection.

## Tests
- Release build zero warnings/errors; BE quote 73 checks PASS, Places 102, Routes 83 PASS (synthetic provider). PostgreSQL 16.13 isolated fixture 12 checks PASS: old baseline migrations, targeted additive migration, actual nine persisted rows, uniqueness, separate classes, idempotent seed, unexpected data refusal, continuity rollback. PostgreSQL localhost only; PGlite socket was incompatible, not counted.
- FE 105/105 node, lint/typecheck, Web export PASS; actual Web fixtures 5 widths + booking 6 layouts PASS including distinct class prices with single DRIVE request and expired/manual retry. No new native signed UAT. D-043 two deferred gates unchanged.
- Native shared Android and iOS exports PASS, not signed-device tests.

## Actual DEV closure
- Render PR#13 commit Live; rates HTTP200 source=database exact nine tiers and minimumBillableDistanceMeters=2000. Set only CustomerFareRates__InitializeDev=false; redeploy exact same commit Live and re-query confirms identical nine active rows persisted, no further initialization required.
- Actual public Vercel preview (public landmarks only): 20,9km/41 phút, Car4 249.150đ, Car7 290.980đ, switch selected total 290.980đ, two-km minimum label shown. No final booking click, no Trip/charge. [Sanitized evidence](evidence/05-v2/2026-12-24-dev-fares.json).
- Overall Phase05 still DONE 4/4; 21/47 total DONE; two deferred gates and 24 TODO unchanged. Next Phase06 trip/quote authorization/idempotency.
