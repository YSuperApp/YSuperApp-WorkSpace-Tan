# 01-001 — FE universal foundation evidence

2026-12-22, Asia/Ho_Chi_Minh. **DONE** for the stated foundation acceptance, not native device/store readiness.

- Code baseline: FE dev fce68b7e71353642382e916ebdd1144fcd05cea9; fetch confirmed origin/dev equality. No runtime source/dependency change in this task.
- Preserved Expo ~58.1.4, React Native 0.88.2, React 19.3.0, TypeScript ~6.0.3, Expo Router ~58.1.1 and server web output. Node v24.18.0, npm 11.16.0.
- Added FE docs/FOUNDATION.md and README link: toolchain commands, existing test-runner scope, routing/responsibility boundaries, Web/iOS/Android plan and explicit signing/device prerequisites. These docs are local, not yet committed/pushed.

| Verification | Actual result |
|---|---|
| npm.cmd run lint | PASS, exit 0 |
| npm.cmd run typecheck | PASS, exit 0 |
| npm.cmd run test:web | PASS, exit 0, 4 HTTP behavior tests; no failed/skipped tests |
| npx.cmd expo install --check | PASS, dependencies up to date |
| npx.cmd expo export --platform android --output-dir .expo/baseline-android | PASS, produced Android .hbc bundle and metadata.json |
| npx.cmd expo export --platform ios --output-dir .expo/baseline-ios | PASS, produced iOS .hbc bundle and metadata.json |
| Web baseline at same code SHA | PASS previously: npm ci / lint / typecheck / build:web / 4 tests, Expo Doctor 20/20, deployed Vercel smoke. See [00-003 evidence](2026-12-22-DEV-BASELINE.md); no redundant web rebuild after docs-only edits |
| Docs and repository hygiene | Links/UTF-8 and git diff --check PASS; native export metadata paths ignored by Git |

Native exports generated assets/bundles, not APK/IPA or installed app. No native directories were created, no expo-dev-client/native package was added and no remote Expo project/configuration/signing/store action was taken. App identifiers, account/device access and actual development/preview builds remain D-013 / Phase 11 prerequisites, not blockers for independent UI work.

The existing Node test runner validates the actual Vercel SSR adapter: root/direct deep-link HTML with exported JavaScript files, unknown-route 404 and HEAD without body. It does not claim native component interactions, Customer E2E, maps, dispatch or payment. No new low-value unit tests or unused test framework were added.

Next: 01-002 brand/design tokens/responsive layouts; 01-003 navigation/platform adapters; 01-004 API/cache/error handling. Follow confirmed [User–Driver boundaries](../docs/06-USER-DRIVER-ALIGNMENT.md), D-022; no Driver/session/statistics implementation.
