# BE merge review —4a06966 / Quyen PR#5

Read-only review for Tan's User roadmap. BE Tan and origin/dev already4a06966246e3d087e86f8cf6c2f54a470b603692, including0de1130. No source rollback, migration, DB update, Redis provisioning, paid booking or Driver edits performed. Render dashboard confirms Live dep-dcl4gfou01pc73eqlpbg at exact4a06966; public Swagger includes Customer trips and identity endpoints. Initial cold probe health502 recovered to warm200 before boundary checks; do not infer operational dispatch readiness from health alone.

## Reuse inventory

| Existing source | User integration opportunity | Gate / limit |
|---|---|---|
| Controllers/Customers/CustomerTripsController.cs | Reuses Customer policy and validated issuer+subject ownership; create/read/cancel resource shape already exists | Coordinate reuse under06-001/002, avoid a second parallel Trip implementation |
| Dispatch/DispatchBookingService.cs | Idempotent request identity, owner-scoped read/cancel, transactional row lock | Quote/fare contract and full cancellation/booking policy still need User integration |
| Dispatch/DispatchGrid.cs, RedisDriverPresenceStore.cs, DriverTripInbox.cs | H3 search and expiring presence/recipient state | No duplicate presence/inbox infrastructure; actual Redis config/UAT required |
| Dispatch/DispatchMatcher.cs, DriverDispatchService.cs | Sequential offers, road ETA shortlist, rechecks and transactional assignment | Reconcile fairness/ranking/seat matching and shared Trip authority before paid User booking |
| Hubs/DriverSessionHub.cs, Dispatch/DriverPresence.cs | Existing Driver SignalR invalidations and REST recovery | Coordinate Customer scopes/events/privacy at08-001/002; do not create separate realtime system |
| Dispatch/GooglePickupRouting.cs | Existing server-side Google pickup ETA integration | This is pickup routing for dispatch; not automatically a User map/search/polyline provider decision; keep server keys off FE |
| Helpers/CustomerAuthentication.cs, CustomerIdentity | Existing separate bearer policy and issuer/subject identity | Reused directly by02-004; no new host issuer/endpoint or shared auth edits |

## Coordination gaps — not accepted changes to owner decisions

1. DispatchTrip currently persists DriverSessionId, and DispatchTripConfiguration has a session FK; DatabaseDriverTripGateway and cancellation settlement query that association. This conflicts with confirmed D-017/D-022 (no Trip-session field/link). Preserve Quyen source and coordinate at06-001/07-001; do not adopt or duplicate that schema silently. Driver session statistics remain Quyen's responsibility.
2. CreateDispatchTripInput currently accepts VehicleType without SeatCount. It cannot express the agreed Car4=4 versus Car7=7 choice at the User boundary. Do not reinterpret nominal seats or change Driver enums; coordinate contract/eligibility at05-001/07-001.
3. New status enum uses Assigned/Arrived/Unmatched, while User proposal names DriverAssigned/DriverArrived/NoDriver. Agree one Backend state contract or explicit mapping before User state/UI consumes it; do not fork Trip state machines.
4. Customer create currently has no authoritative quoteId/fare boundary. Payment is preference only, not proof of settlement; scheduled-trip support is present but not User acceptance. Do not mark Phase05/06/09 done or enable paid booking from this merge alone.
5. Default DriverTrips provider becomes Database; migrations and one-replica session/SignalR constraints described by the module need operational coordination. No migrations or real Redis/Routes billing/UAT were performed by this task. Existing session statistics/gateway ownership is retained.

## Verification relevant to02-004

Isolated git-archive snapshot4a06966, no real .env: .NET8 build0 warnings/errors,34 Customer identity/policy and37 DEV session checks PASS (71 total), no DB contacted by this verifier. Actual Render boundary evidence in2026-12-22-SUPERAPP-live-boundary.json: warm health200, default host port no network, synthetic host lease rejected by actual CustomerBearer and remains Guest, rejected fixture released. No shared test account login/revocation was needed. This does not verify Redis, transaction contention, migrations, Driver GPS, live route billing or Dispatch acceptance.
