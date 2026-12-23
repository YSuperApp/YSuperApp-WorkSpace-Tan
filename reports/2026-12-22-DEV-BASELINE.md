# 00-003 - DEV baseline verification

Date: 2026-12-22 (Asia/Ho_Chi_Minh). **Status: DONE.** This verifies deployment/tooling baseline; it does not complete Customer booking functionality or UAT.

## Source and deployment evidence

| Target | Verified source / state |
|---|---|
| Workspace | main, base 8d87a0e155f7a8f300cb451a4931b8f22b4f855b; documentation updates remain local |
| BE | Tan = origin/dev = origin/Tan at 1cd5714193982d2c3f56f438cbe1bf4b17086b03 |
| Render | Existing dashboard confirms branch dev, last successful live SHA 1cd5714193982d2c3f56f438cbe1bf4b17086b03 |
| FE | dev = origin/dev at fce68b7e71353642382e916ebdd1144fcd05cea9; clean checkout after push |
| Vercel | [Deployment DSxT74rEL](https://vercel.com/tdrake11s-projects/ymo-fe-user/DSxT74rELadzKSpkuTB9Jdi1wLRv) Ready; source dev/fce68b7e71353642382e916ebdd1144fcd05cea9; designated alias ymo-fe-user.vercel.app |
| GitHub check | Vercel commit status success for fce68b7e71353642382e916ebdd1144fcd05cea9 |

User explicitly approved FE commit/push after the initial auto-review refusal. Commit [fce68b7](https://github.com/YSuperApp/YMo-FE-User/commit/fce68b7e71353642382e916ebdd1144fcd05cea9) contains exactly the eight reviewed FE files and was pushed to origin/dev. No BE source, Driver FE, Quyen, application main branch or dashboard settings were changed. dev/Tan are the explicitly designated persistent working branches; no temporary branch/PR was created or merged.

## Root cause and change

The initial Vercel deployment was Ready but returned 404. Its log showed vercel build completing in 62ms, no Expo installation/export, and no prepared files for cache. FE app.json uses SDK 58 server output, which needs both client assets and SSR code.

- Added api/index.ts using the official expo-server Vercel adapter.
- Added vercel.json: explicit npm run build:web, public dist/client output, dist/server/** included in the function and page rewrites to /api/index. Kept web.output=server.
- Declared SDK-compatible expo-server, Node 24 development types, ESLint dependencies/config, typecheck/build:web/test:web scripts. tsconfig explicitly loads expo/types and node. This fixes clean-checkout CSS ambient type errors and Node import typing without weakening strict checks.
- Added four real HTTP tests against the actual SSR handler/export and documented commands in README.
- Changed files: README.md, api/index.ts, eslint.config.js, package.json, package-lock.json, tests/web-hosting.test.cjs, tsconfig.json, vercel.json.

Lockfile comparison: 257 entries added, none removed; only existing @types/node (26.6.12 -> 24.19.5) and matching undici-types (8.9.0 -> 7.24.6) versions changed. Other existing package versions preserved. Temporary src/types/expo.d.ts was removed after consolidating ambient types in tsconfig.

## Local verification

Environment: Windows, Node v24.18.0, npm 11.16.0. Use npm.cmd/npx.cmd when PowerShell blocks .ps1 entry points; no machine execution policy change. Installed official .NET SDK 8.0.428 under ../.tools/dotnet with NoPath; no global PATH edit.

| Check | Observed result |
|---|---|
| npm ci --no-audit --no-fund | PASS, exit 0, final lockfile |
| npm run lint | PASS, exit 0 |
| npm run typecheck | PASS, exit 0 |
| npm run build:web | PASS, exit 0, server + client export |
| npm run test:web | PASS, exit 0; 4 passed, 0 failed/skipped: root HTML, direct /explore HTML, unknown-route 404, HEAD empty body; script files exist in export |
| expo install --check | PASS, dependencies up to date |
| expo-doctor | PASS, 20/20 |
| dotnet restore YMo-BE.csproj | PASS, exit 0 |
| dotnet build YMo-BE.csproj --no-restore | PASS, exit 0, zero warnings/errors |
| Local browser root + direct /explore | Rendered starter; no console messages; JS/CSS 200/304 |

BE already tracks bin/obj. Build artifacts were initially restored after baseline build; background IDE/dotnet subsequently regenerated some tracked obj files. Source diff excluding generated paths remains empty. These files are unstaged and must not enter a task commit. No DB migration/seed or business writes were executed.

## Post-deployment DEV verification

After the new deployment became Ready and GitHub status success:

| Request / browser check | Result |
|---|---|
| GET https://ymo-fe-user.vercel.app/ | 200 text/html, SSR document |
| GET https://ymo-fe-user.vercel.app/explore (direct navigation) | 200 text/html |
| Five JavaScript sources extracted from root HTML | All 200 application/javascript |
| GET /__baseline_route_does_not_exist__ | 404 text/html |
| HEAD / | 200, zero body length |
| Real Chrome root and direct /explore | Expo starter renders; no console messages on either page |
| GET https://ymo-be-devt.onrender.com/health | 200 Healthy, including fresh post-deploy recheck |
| Existing Render Swagger | 200, Driver/Admin/WeatherForecast paths; no Customer/Quote/Trip API |
| Existing Driver current, no token / no Origin | 401 |

This meets the original 00-003 acceptance: branch mapping, local FE/BE build baseline, Render health, Vercel smoke and source SHA evidence. Previous failure/blocker history is retained in WORK-LOG.

## Remaining issues / scope boundaries

- Render rejects FE-origin GET/OPTIONS on /api/driver/sessions/current with 403 ORIGIN_NOT_ALLOWED. Record this for API integration task 01-004; adding Customer FE to shared runtime CORS needs owner coordination and preservation of Driver origins. It is not an extra acceptance gate silently added to 00-003. No CORS/auth bypass or environment edit performed.
- npm audit reports 12 high + 2 moderate findings in Expo dependency chains. Triage compatibly before release; no force-fix/major downgrade during baseline work. No production-readiness claim.
- Follow-up: 00-004 base alignment is now confirmed directly by Tan; D-011/D-016/D-019 confirmed within recorded scope, D-022 supersedes session-statistics proposals. Exact integration details remain Phase 07/08 coordination, not a foundation blocker. See [current alignment](../docs/06-USER-DRIVER-ALIGNMENT.md).
- Native builds/devices, Customer E2E and authenticated Driver/Admin regressions were not run. Phase 01 native plan/test-runner acceptance is a separate task.
- Normalized roadmap 00-001 no-dependency sentinel from em dash to ASCII hyphen, matching scripts/progress.py. Node validation checks task shape/IDs/phase/status/dependencies/readiness; Python itself is unavailable through the Windows app alias in this shell.

References: [SDK 58](https://docs.expo.dev/versions/v58.0.0/), [Expo Vercel SSR adapter](https://docs.expo.dev/router/web/server-runtime/#vercel), [TypeScript](https://docs.expo.dev/guides/typescript/). Installed package declarations were also inspected.
