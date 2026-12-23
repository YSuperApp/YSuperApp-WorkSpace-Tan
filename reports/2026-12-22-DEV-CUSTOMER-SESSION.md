# 02-002 — DEV Customer sessions

Status DONE after enabled runtime verification below. Base BE dev/Tan55bef1913627944169885318459911e686cdd4fa; colleague changes preserved intact. No Program/Driver/DbContext/migration or .env edits by this task.

## Contract and gates

POST /api/customer/dev-session accepts only account/secret JSON, <=4096-byte body, bounded fields and <=72 UTF8 secret bytes. Unknown properties (subject/role/enabled) are rejected. Aliases map only to server-configured dev:-namespaced subjects after BCrypt verification (cost12). No default accounts, cleartext configured secret, arbitrary ID or production login.

Issuance needs both IHostEnvironment.IsDevelopment and CustomerDevSessions.Enabled=true; default is false. Production/Staging refuse issuance even with Enabled=true. Configured Development requires 1–10 unique aliases/subjects, valid hashes and separate CustomerJwt config; partial/invalid config fails startup. Existing CustomerBearer retains standard validation and additionally rejects marked DEV tokens unless this instance has an active unexpired session. Non-DEV Customer principals and Driver/Admin defaults retain02-001 behavior.

Response includes accessToken/tokenType/expiresAt/validated identity, no refresh token. Nominal TTL default300s, allowed30–900; exact expiry checked server-side despite JWT clock skew. One active token per configured subject; re-login replaces old token, POST /api/customer/dev-session/logout revokes current token, restart invalidates all. Bounded in-memory state is deliberately single-instance DEV-only, not production persistence.

Dedicated named rate policy is global to this DEV instance: default10 attempts/minute, configurable1–30, queue0, automatic replenishment. This avoids attacker-controlled partition keys. Existing Driver policies are untouched. Responses are no-store. Future FE must keep tokens in memory, call server logout and clear/abort on identity change; secrets/tokens never in public env or URLs.

## Verification

Build0 warnings/errors. Existing34 identity/Driver/Admin checks PASS plus37 DEV HTTP/gate/expiry/revocation/rate checks PASS (71 total). Tests use synthetic config, isolated real Kestrel hosts, controllable clock, no DB or real .env. Includes default-off/Production/Staging, allowlist credentials, spoofed payloads, exact expiry, logout/re-login/restart, rate rejection, oversized body413, empty/duplicate accounts and unsafe settings. No runtime account provisioned or enabled yet.

Boundary test initially exposed shared ApiExceptionMiddleware mapping body-limit exception to500. Fixed only the new DEV action via a scoped exception filter, preserving413; no shared middleware edits. Separate follow-up for owner review: assess global BadHttpRequestException status mapping outside this endpoint; not implemented in this task.

## Runtime configuration plan (not applied)

- Merge through Tan -> PR dev after explicit authorization; default remains disabled until configured.
- Only on existing DEV Render service (server Development required; never alter ASPNETCORE_ENVIRONMENT): add missing CustomerJwt SigningKey/Issuer/Audience and CustomerDevSessions Enabled/LifetimeSeconds/RequestsPerMinute/Accounts0 Alias/Subject/SecretHash. Preserve every Driver/CORS/DB entry and any existing Customer settings; stop if an existing Customer key would be overwritten.
- Generate fresh random backend signing key and account credential via opt-in verification command --prepare-dev-config. Store only under ignored .local/customer-dev-session.env and .local/customer-dev-credential.json; refuse overwrite, print no values. Operator credential JSON never uploaded, committed or copied to chat/logs/public FE variables. The backend env contains only a BCrypt hash for the account secret.
- Proposed alias test-customer-01 -> dev:test-customer-01, issuer ymo-customer-dev, audience ymo-user-dev, TTL300s,10 attempts/min. No production identity data. Runtime provisioning/redeploy not yet authorized or performed.
- Verify default-off deployment first; after approved activation test actual DEV login/identity/logout/rejection/CORS, without logging bearer tokens or credentials. Runtime Production gate, exact expiry and rate edge cases remain covered locally without flooding a shared service.

Private provisioning helper is test/tool code excluded from the production project; .local paths verified ignored. No dependencies added. DEV backend currently health200 and Swagger200; this is a readiness observation, not proof that new session endpoints were deployed or enabled.

## PR review checkpoint

Commit e57445c733c1bb94bcb239c150204545d3146c2a pushed to persistent Tan; [PR #4](https://github.com/YSuperApp/YMo-BE/pull/4) targets dev55bef1913627944169885318459911e686cdd4fa. GitHub confirms open, mergeable, one commit/11 files/337 additions/2 deletions. Combined commit statuses list is empty; this is not a CI pass. Build and71 local checks above apply to this exact source. Runtime merge/activation approval requested; no merge, credential generation or Render configuration performed. Task remains IN_PROGRESS pending that decision and deployed verification.

- Pre-release dependency check: .NET SDK package --vulnerable --include-transitive completed successfully against api.nuget.org; no vulnerable packages reported. No dependency changes.

## Approved merge and deployed checkpoint (historical default-off)

Owner explicitly approved merge and DEV configuration, with a fresh dev check required. Fetched origin: dev55bef1913627944169885318459911e686cdd4fa still contained Quyen PR#3 and no newer merge. Reviewed the unchanged11-file Customer/test diff. PR#4 merged at3d6252ac12d83fa1e538f4e0aaecd79717bbfbe9; GitHub re-fetch confirms merged. Local/remote Tan and origin/dev match this merge; both55bef19 and e57445c remain ancestors. Persistent Tan retained by team policy. No push directly to dev or source edits in colleague modules. GitHub reports no push workflow runs, not a CI pass.

Render Live dep-dcl3ce49v7es739tqqv0 points to exact3d6252a. Six deployed default-off checks PASS: health200, valid-shaped DEV login404, anonymous Customer401, anonymous Driver session401, trusted FE preflight204 with exact origin, untrusted origin403. See [machine-readable smoke evidence](2026-12-22-DEV-CUSTOMER-SESSION-smoke.json). Local71 checks and clean build still apply to identical source.

Private config generated under ignored BE .local; no values printed or committed. Original dotnet run invocation changed the working directory to the verifier project, so the repository-root guard correctly stopped before creating files. Successful invocation from BE root: ..\.tools\dotnet\dotnet.exe tests/CustomerIdentityVerification/bin/Debug/net8.0/CustomerIdentityVerification.dll --prepare-dev-config. This corrects the README invocation operationally; no new source change made. Existing files must not be regenerated or overwritten.

BLOCKED: Render UI import is open on the existing page15, but native upload_file rejects the authorized D:/Work/YSuperApp/YMo-BE/.local/customer-dev-session.env path as outside its configured workspace roots (both Windows and forward-slash path formats). Local browser automation endpoint unavailable. No Customer configuration saved or imported; no existing Driver/CORS/DB/ASPNETCORE setting changed. This is a tool path restriction, not missing owner approval. No secret copied to chat, clipboard or logging output.

Operator step: in the existing Render Add from .env dialog, choose only YMo-BE/.local/customer-dev-session.env, select Add variables, then Save, rebuild, and deploy. Do not upload customer-dev-credential.json. After that, verify exact deployed commit and perform credential login, identity, re-login/logout and rejection checks without printing tokens. Credentials remain in ignored local JSON for the operator. Rollback for activation: set only CustomerDevSessions__Enabled=false and redeploy; do not roll back colleague code or touch DB. Task02-002 remains BLOCKED pending import and positive runtime verification;02-003 remains TODO because it depends on02-002. No DONE claim.

## Render owner configuration update
Owner supplied evidence that Customer configuration was entered. Dashboard confirms Environment updated deployment dep-dcl3qqvlk1mc73f415pg, commit3d6252a, In progress. Previous assertion that configuration had not been entered was too broad:404 only established the endpoint was unavailable on the responding runtime. Upload/import blocker superseded; do not ask owner to re-enter keys.02-002 restored IN_PROGRESS pending Live and real login/identity/logout tests;02-003 integration still pending. No secret values copied to reports/logs.

## DONE — enabled runtime verified
Owner had entered all Customer settings; Environment updated deployment dep-dcl3qqvlk1mc73f415pg at exact3d6252ac12d83fa1e538f4e0aaecd79717bbfbe9 was initially In progress, then Deploy succeeded/Live. Earlier404 was not evidence that settings had not been entered. No owner re-entry or further approval needed.

16 enabled runtime checks PASS: health, valid credential issuance200, no-store, exact FE CORS, grant identity/type, bounded300s expiry, authenticated identity200/matching identity, Driver endpoint denial401, re-login200/revoked old token401/new token200, logout204/revoked token401, incorrect credential401 and role-spoof400. All issued verification tokens revoked. Evidence: [enabled smoke](2026-12-22-DEV-CUSTOMER-SESSION-enabled-smoke.json). Existing71 local checks cover default-off/Production/Staging/exact expiry/restart/rate/config boundaries. No production issuer, DB/profile or Driver source changes. Task02-002 acceptance met; previous upload/runtime blocker superseded.

Actual FE dev e5567c7 store and transport also passed7 checks against the same Render runtime: Guest start, real grant activation/mapping, authenticated REST, resume revalidation, logout to Guest and protected-call denial after logout. Evidence [FE real API](2026-12-22-FE-CUSTOMER-SESSION-real-api.json). This is not browser/native UI login UAT;02-003 continues for DEV visibility and responsive/browser acceptance.
