# 02-001 Customer identity / policy

Status DONE — explicit owner merge approval received, PR merged and exact-SHA Render verification passed.

## Implemented and verified in isolation

- New CustomerAuthentication helper registers named CustomerBearer and Customer policy, without changing Driver/Admin defaults. Existing JWT validation library handles issuer/audience/key/expiry/algorithm validation; no custom cryptographic algorithms. Customer key and audience must differ from Driver/Admin. No CustomerJwt configuration means Customer denies401 while Driver continues. Partial/unsafe configuration fails closed.
- New CustomerIdentity maps exactly one authenticated Customer identity to the immutable, case-sensitive pair (iss,sub), with unique bounded claims and one Customer role. No mapping from email/phone or FE customerId. Owns checks both issuer and subject. This is a logical owner key, not a new persisted customer profile/foreign key; local profile/DB mapping can be added with the relevant feature and coordinated migration.
- New GET /api/customer/identity only returns that authenticated pair through a separate Customer DTO. Controller contains no session issuance or profile business logic. No production login/host protocol assumption; DEV issuance follows02-002, host integration follows02-004/D-012.
- New tests/CustomerIdentityVerification console verification project uses existing dependencies and real isolated Kestrel HTTP hosts, no DB or real credentials. 34 checks PASS: valid/missing/wrong role, missing subject, wrong issuer/audience/key, expiry, malformed JWT, cross-scheme isolation, Driver/Admin regressions, ownership/query spoof prevention, unconfigured Customer and unsafe config. Build0 warnings/errors.

## Owner-approved shared-file integration (applied)

Program.cs currently calls builder.Services.AddDriverAuthentication(builder.Configuration). Applied owner-approved additive change immediately after that line:

    builder.Services.AddCustomerAuthentication(builder.Configuration);

No Driver helper edit, default scheme override, DbContext or migration changes. Program.cs differs on Quyen: inspect and retain those changes when merging; this proposal must stay one additive Customer registration only. No production CustomerJwt config/tokens need enabling for this task; deployed default should remain401 until02-002.

Repository owner must coordinate this shared-file edit before application, per explicit User/Driver ownership instructions. Once coordinated: apply line, run verification/build, review Tan diff, commit/push Tan and PR into dev; Render checks after authorized merge. No DONE claim before those acceptance checks.

## Current PR / shared integration evidence

Owner explicitly approved the exact Program.cs registration and Tan-to-PR workflow. Registration applied as one additive line; build passed with0 warnings/errors; final34 checks passed (including oversized/control-character subjects). Customer DTO is separate in DTOs/Customers. The logical issuer+subject owner key is implemented and exercised, not a persisted profile/local-ID claim.

Commit150ebfc492a5ccfc61a70fd47dc26e9722a5126f pushed to persistent Tan. [PR #1](https://github.com/YSuperApp/YMo-BE/pull/1) targets dev1cd5714:8 files/189 additions/0 deletions, no Driver/DbContext/migration changes, no generated artifacts/secrets. Inherited gitignore excludes tests, so only the three exact authored verification files were explicitly staged with -f; production project already excludes tests/**/*.cs.

GitHub PR fetch reports mergeable=true; status list and pull_request workflow runs are empty, not a claim of a remote CI pass. Local reviewed/build/verification evidence supplies current validation. Auto-review rejected merge because the preceding approval was interpreted as PR creation only; no merge occurred, no bypass attempted. Requested owner explicitly authorize merge/deploy. Render verification remains outstanding and task is not DONE. The persistent Tan branch must be retained.

Final handoff:02-001 remains BLOCKED, not DONE;8/47 DONE +1 BLOCKED +38 TODO. Owner approved shared registration and PR creation, but auto-review requires explicit merge approval; request is pending. Do not ask again for the Program edit. Once merge approved, use expected head150ebfc, retain persistent Tan, verify remote dev and Render source/health/Customer401/Driver401/CORS before closing. Workspace docs local; no FE change.

## Final acceptance — DONE

Owner explicitly approved merging PR#1 after the initial automatic review rejection. Rechecked head150ebfc/base1cd5714/mergeable; merged via GitHub with expected-head guard. GitHub reports merged=true/closed, merge SHA42b7042ca404077b9833af7c953af28d632deca7. No bypass/alternate execution used.

Remote dev contains the reviewed changes; local/remote persistent Tan fast-forwarded to the same merge commit. Default main was not changed; persistent dev/Tan strategy explicitly exempts these branches from temporary-branch deletion. No temporary branch created. Source diff empty; pre-existing/generated tracked bin/obj remain unstaged.

Render dashboard confirms Live deployment dep-dcl2ldgn74is73cm2aeg, commit42b7042, triggered by Auto-Deploy. [Seven deployed checks](evidence/02-001/render-smoke.json) PASS: health200 Healthy, anonymous Customer401, query-ID spoof attempt401, synthetic invalid token401, FE preflight204/ACAO, untrusted origin403/noACAO, Driver anonymous401/ACAO. This verifies fail-closed deployed wiring; valid/wrong-role/ownership scenarios are exercised by34 isolated HTTP/identity checks, not a claim that production Customer tokens were issued. CustomerJwt runtime is not enabled by this task.

Build0 warnings/errors and34 verification checks are from the exact merged source tree; merge only adds metadata, so no redundant test rerun. GitHub returned no commit status/workflow runs for the reviewed source; this is not represented as passing remote CI.

All original02-001 criteria met at this foundation boundary. Phase02 is1/4;9/47 DONE,0 BLOCKED,38 TODO. Next02-002 implements server-gated DEV issuance separately; D-012/host production remains open. Historical IN_PROGRESS/BLOCKED/coordination sections above are superseded by this final result. Workspace docs/evidence remain local; FE unchanged.
