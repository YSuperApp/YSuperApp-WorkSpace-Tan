# 01-004 — API layer, cache and connection errors

Status: DONE — owner-approved runtime configuration applied; Render and Vercel redeploy verification passed.

## Implemented / verified locally

- Environment-driven origin, safe ApiError kind/status/messages, required unknown-to-DTO decoder, public health text decoder. HTTPS origin only; optional local loopback HTTP outside production. No hardcoded runtime token/base origin, persistent token storage or new auth flow.
- Overall deadline/caller cancellation covers token provider, fetch, body and retry waits. GET-only transient retry (default one, cap two), bounded Retry-After; mutations and 401/403/decoding never auto-retry. Cookies omitted; redirects rejected; no CORS bypass.
- Opt-in per-instance public GET cache: TTL max60s, 32 entries, 256000 characters/entry, server private/no-store/no-cache honored, fresh decode per read, generation invalidation and 401/mutation/explicit clear. Token-provider clients never use this cache. No global SSR cache.
- 26 API tests PASS (21 focused cases + 5 real local HTTP integration cases); lint/typecheck PASS. Web build + 7 SSR tests and 3 contrast/logo tests PASS.
- Full app Android/iOS exports PASS. Because no Customer screen consumes the client yet, also separately exported API entry through Metro/Hermes for both platforms; source maps contain all six API modules. Ignored API entry artifacts/source maps are summarized in [API module exports](evidence/01-004/api-module-exports.json). Not device networking/UAT proof.
- Browser local harness (not an app route): local shared client health decoded healthy, Render request produced safe network error under CORS. Shared client -> real Render health from Node decoded healthy. No browser cross-origin success claimed.
- Initial Render cold probes returned502; later health returned200 Healthy. FE-origin health has no allow-origin; protected /api path returns403 without ACAO. Runtime CORS keys1–4 exist; no edit performed.
- npm audit: 0 critical,12 high,2 moderate in existing Expo/tooling tree, unchanged dependencies. Not a security-clean production release; triage remains before Phase11 release. Node24 emits MODULE_TYPELESS_PACKAGE_JSON warning during TS test imports; tests pass, root module semantics retained.

## Approved DEV configuration (not yet applied)

1. Render existing YMo-BE-DevT service: append Cors__AllowedOrigins__5=https://ymo-fe-user.vercel.app; preserve every existing key/value/origin, use existing code/policy and redeploy configuration. Recheck available index before saving. No BE source/Driver/auth modifications.
2. Vercel YMo-FE-User environment used by dev/public alias: set EXPO_PUBLIC_API_BASE_URL=https://ymo-be-devt.onrender.com if absent, rebuild existing dev target. This is a public origin, not a credential. Existing dashboard target label Production is the configured dev-branch target; do not change branch/main/settings beyond this variable.
3. Verify exact-origin preflight ACAO, health readability headers, unauthenticated existing protected endpoint401 (no auth bypass), untrusted origin403, existing Driver origins preserved, same deployed SHA and FE smoke.
4. Rollback only newly added environment entries and redeploy previous config; do not replace the allowlist.

Why approval: installed [security-and-hardening skill](C:/Users/tantr/.codex/skills/security-and-hardening/SKILL.md) places “Changing CORS configuration” under “Ask First (Requires Human Approval)”; repository shared configuration also requires coordination. The FE diff/tests and this exact proposal are ready for review. No configuration writes yet.

CORS/auth baseline persisted at [cors-before.json](evidence/01-004/cors-before.json): correct protected route /api/driver/profile returns401 without Origin and403 for FE/untrusted Origin; FE preflight403; health200 without ACAO. This is a runtime allowlist dependency, not permission to bypass authentication. Exact configuration proposal approval is pending. FE working tree is clean; Vercel verification completed for da49b7c.

## Deployed FE result and blocker

[Deployment BRmmj1FyU7C6Amz2RS4eNAYQFAHd](https://vercel.com/tdrake11s-projects/ymo-fe-user/BRmmj1FyU7C6Amz2RS4eNAYQFAHd): GitHub Vercel status success; dashboard Ready,1m19s, dev/exact da49b7c7a62f45059d3a09f921361bd0971eaa51, public alias assigned. [Live HTTP](evidence/01-004/vercel-http.json): root/service-query200, unknown404, five JS assets200; live root browser has no console errors/warnings. No Customer feature calls are claimed: the module remains a foundation to be consumed from Phase02 onward, without diagnostic/product UI. Browser harness is only a local test file.

Final total:26 API +7 SSR +3 design =36 passing tests; lint/typecheck PASS. Dedicated final API entry native compile evidence is separate from unchanged full-app bundle exports. No native device UAT. FE tree clean and HEAD equals origin/dev; dev/Tan retained as persistent branches. Workspace docs/evidence local/unpublished.

Task remains BLOCKED until project owner explicitly approves the exact configuration proposal and cross-origin preflight/readability/auth/negative-origin checks complete. Request was sent asynchronously; absence of a reply is not approval. No configuration writes have occurred. No new shared BE/Driver source changes are needed for this proposal. Independent FE work is implemented, tested and deployed; future Customer identity/auth work remains Phase02 and requires its own shared-auth coordination.

## Owner approval and current access blocker

Tân explicitly approved applying both configuration changes: “Tôi duyệt bạn hãy tự bổ sung cấu hình đi”. This authorization persists; do not request approval again. Recheck current origin keys and preserve all Driver entries before applying the previously reviewed changes.

Attempted existing Chrome/DevTools dashboard access: snapshot did not return, followed by list_pages also not returning; both interrupted after waiting. The fallback official Vercel CLI whoami returned Logged out. No Render/Vercel credential environment variables were available by name; no credential files or browser authentication material were extracted. CLI was invoked through temporary npm tooling, without project dependency changes. No temporary deployments or new projects created.

Actual blocker is management access, not approval. Restore the existing authenticated Chrome/DevTools connection, then append the exact FE origin, configure public Vercel base URL, redeploy and perform the approved positive/auth/negative-origin checks. Do not mark DONE until runtime changes and verification actually succeed.

## Configuration applied after connection restored

Reused existing Render and Vercel tabs; no new tabs opened. The tool catalog exposes Chrome DevTools, not /brower. Earlier agent-created test tabs are no longer present, so no user tabs were closed.

Render: appended Cors__AllowedOrigins__5=https://ymo-fe-user.vercel.app without changing existing keys1–4; Save/rebuild/deploy completed Live at dep-dcl29bc0916s73ch9akg, source1cd5714 unchanged. [After-config checks](evidence/01-004/cors-after.json): FE health200 with ACAO, FE preflight204/ACAO, protected endpoint401/ACAO without JWT, untrusted origin403/noACAO. No Driver/BE source edits.

Vercel: first save was rejected by automatic review due Production label versus DEV scope. Read-only environment Branch Tracking confirmed dev explicitly, same DEV alias; retried only after presenting this new scope evidence, and review allowed the save. The public-prefixed variable must use visibility Config (Secret rejected by Vercel validation); saved EXPO_PUBLIC_API_BASE_URL=https://ymo-be-devt.onrender.com successfully. No branch/domain settings changed.

Selected Redeploy of current dev/API foundation source, cache unchecked. Vercel opened Verify Your Identity requiring account 2FA. Do not bypass it via Git/CLI or solicit MFA codes in chat. Owner asked to complete verification directly in existing Vercel tab. Redeploy is not confirmed completed, current alias still only has earlier build evidence. Task remains BLOCKED until verification/redeploy/Ready and smoke complete. Historical blocker sections above describe earlier state and are superseded by this latest section.

## Final acceptance — DONE

Owner completed MFA directly; deployment [HLh3fd8w2YwuJ4YDkpdc38uCx8pA](https://vercel.com/tdrake11s-projects/ymo-fe-user/HLh3fd8w2YwuJ4YDkpdc38uCx8pA) Ready (2m6s), exact dev/da49b7c7a62f45059d3a09f921361bd0971eaa51, public alias assigned. New public API origin Config applied to the existing environment proven to track dev; no branch/domain changes.

[Post-config Vercel evidence](evidence/01-004/vercel-config-redeploy.json): root/service-query200, missing404, five scripts200 JavaScript, HEAD200 empty (9 checks). Browser direct service query: correct heading/current link, no horizontal overflow, no console warnings/errors. [Render after-config evidence](evidence/01-004/cors-after.json): health200/ACAO, preflight204/ACAO, unauthenticated protected profile401/ACAO, untrusted403/noACAO. Existing origin entries1–4 untouched; appended5 only. Runtime Customer/Driver business E2E remains later phases; these are transport/config and auth boundary checks, not a claim that Customer screens already use the API.

All original01-004 acceptance met: env-based origin, typed/decoded transport, timeouts/cancel, safe errors/retry and cache tests;36 prior code tests and lint/type/build/native/module compile evidence remain valid because this step only changed external config. No redundant code tests or new source changes. Native device UAT/audit remediation still tracked for release. Historical BLOCKED sections are superseded by this final result.

ROADMAP/PROGRESS/WORK-LOG updated:8/47 DONE,0 BLOCKED,39 TODO; Phase01 DONE4/4. Next02-001. No extra browser tabs opened; original dashboard tabs reused, previous temporary test tabs no longer present. Workspace records remain local; persistent FE dev/BE Tan retained.
