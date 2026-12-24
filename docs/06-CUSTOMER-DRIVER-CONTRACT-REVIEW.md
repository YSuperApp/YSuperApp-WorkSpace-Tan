# Historical review — superseded by confirmed User–Driver alignment

**ARCHIVED DRAFT: do not implement its proposed session aggregate ownership or project-wide blockers.** D-049 (24/12/2026) now allows reuse of the existing assignment-session relationship; do not reimplement this historical proposal. Current authority: [confirmed alignment](06-USER-DRIVER-ALIGNMENT.md), D-022 ownership and D-049 linkage. The body below is retained only as historical review evidence.

Date: 2026-12-22 (Asia/Ho_Chi_Minh). Status: BLOCKED pending agreement with the BE Driver owner and project owner. This is a code review and proposal, not an approved contract or an implemented API.

## Verified baseline

- BE Tan and origin/dev: 1cd5714193982d2c3f56f438cbe1bf4b17086b03 after fetch.
- origin/Quyen: ef2462638281e130d714b29901190672dd72d0e4; five changed files relative to dev: Program.cs, Services/DemoDriverTripGateway.cs, Services/DriverSessionService.cs, appsettings.json, compose.yaml. No merge or source changes performed.
- Render OpenAPI returned HTTP 200: Driver/Admin paths exist; no Customer booking, quote or Trip API paths. This confirms exposed capabilities, not the deployed source SHA.
- BE restore/build passed with SDK 8.0.428, zero warnings/errors. No database migrations, seeding, business writes or authenticated Driver scenarios run.

## Review matrix

| Boundary | Evidence in current BE | Proposed rule / open agreement |
|---|---|---|
| Vehicle identity and capacity | Enums/DriverEnums.cs: Motorcycle=1, Car=2. Entities/DriverVehicle.cs already has nullable SeatCount. Vehicle configuration/DTO accept seats 1..64; unique vehicle per driver. | Preserve enum IDs. Agree meaning of SeatCount (includes driver or passenger capacity), exact motorcycle/car4/car7 eligibility and behavior for null/other seat counts. Existing field alone does not define a service tier. |
| Driver eligibility | Services/DriverEligibilityPolicy.cs checks approved profile/vehicle/documents, contract, expiry and vehicle ownership at session opening. | Dispatch must also recheck eligibility inside assignment transaction; agree freshness/operating area and heartbeat requirements. Do not call the session-start policy unchanged for assignment: its open-session check requires no current session. |
| Session ownership | DriverSession has DriverId; DriverRepository.FindSessionAsync filters driverId + sessionId. Open-session unique index: EndedAt IS NULL. | Trip must link the assigned driver AND that exact DriverSessionId; validate their relationship server-side. Never accept driver/session ownership solely from FE. |
| Assignment lock | Interfaces/IDriverIntegrations.cs explicitly requires same DriverProfiles row lock and Active + IsOnline. DriverRepository.WithDriverLockAsync uses ReadCommitted + SELECT FOR UPDATE before saving/committing. | Agree one transaction for trip claim + driver profile lock + session/eligibility checks and server uniqueness for an active assignment. Agree lock order for a trip and driver, reject/timeout/retry semantics, and unique-constraint/concurrency behavior. No speculative schema migration yet. |
| Session lifecycle | DriverSessionService.Fence sets Closing and IsOnline=false. FinalizeAsync keeps Closing while trip summary unavailable or HasInProgressTrip=true. TripSettledAsync can retry finalization. | Preserve Closing fence; define which nonterminal Trip states count as in progress (including assigned/en-route), terminal cancellation behavior and post-commit settlement notification. Never reopen session or fake zero counters to finish a real trip. |
| Authoritative trip adapter | IDriverTripGateway.ReadSessionAsync(driverId, sessionId) and CountCompletedInPeriodAsync(driverId, start, end). Program.cs registers UnavailableDriverTripGateway; it fails with 503 TRIP_INTEGRATION_UNAVAILABLE. | Customer/Trip domain should supply authoritative adapter once Trip model is agreed. Define completed counts, time boundaries [start,end), UTC completion timestamp and cancellation handling. No client counters. |
| Quyen work | Quyen adds configurable Demo gateway reserved for demo dataset and retries sweep in EligibilityAsync for Closing sessions. | Owner must decide integration order of Quyen work and real Trip adapter DI. Do not overwrite or merge this work automatically; demo gateway is not booking integration evidence. |
| Identity and authorization | Helpers/DriverAuthentication.cs has distinct DriverBearer/AdminBearer and policies Driver/DriverAdmin. DriverSessionHub authorizes Driver policy and joins driver-specific group. | Customer requires separate scheme/policy and identity mapping (02-001). Customer must not join Driver hub or query private documents. Agree minimal driver summary exposed only to authorized trip owner. |
| Location/events | DriverSessionHub exposes SessionChanged and application Heartbeat for driver session; transport ping is not heartbeat. No Customer tracking contract/driver location model observed in reviewed interfaces/entities. | Agree location producer, expiry and precision; trip groups scoped to authorized actors; event id/version/time, snapshot recovery and allowed state-transition actors. Do not invent implemented location/dispatch endpoints. |

## Ownership and shared-file proposal

- Tan owns new Customer/Quote/Booking/Trip DTOs, controllers, services and repositories within existing YMo_BE folders; exact implementation follows accepted tasks.
- Driver owner retains Driver profile/auth/session lifecycle and Driver app source. Never edit Quyen branch or Driver FE.
- Program.cs DI/auth/CORS, AppDbContext, EF migration snapshot, enums, DriverSessionService and runtime configuration require coordinated minimal diffs. Record agreed owner and integration order before implementation.
- Forward-only migrations must be generated against fresh dev with colleague migrations reviewed; no database reset or real environment migration in this review.
- No confirmation has been received. D-011 remains OPEN. No messages were sent to colleagues.

## Checks required before acceptance

1. Driver/project owners agree capacity/service classification, assignment ownership/locking, active-trip definition, session/settlement integration, auth exposure and shared-file ownership in a recorded review.
2. Capture typed request/response/event and error examples before FE integration; apply existing DTO/error naming conventions. Endpoint paths in docs/03 remain draft.
3. Plan integration coverage: two concurrent claims of one trip, two trips for one driver, stale/Closing/offline/suspended/ineligible sessions, wrong driver/session linkage, rollback on failure, duplicate acceptance/settlement, exact session counters and UTC period boundaries.
4. Include role/ownership isolation and Driver/Admin regression; no claims of these tests passing in this review.

## Blocker and next work

- Unblock owner: BE Driver owner + project owner. Required input: recorded approval or corrections to the matrix and shared-file responsibilities, including handling of Quyen changes.
- Dependent tasks stay TODO: 02-001, 05-001, 06-001, 07-001 and downstream dependencies.
- Independent 00-003 baseline verification was continued. No source changes are justified by this unapproved proposal.
