# Architecture and boundaries

- Next.js: presentation, navigation, catalog browsing, playback UI and admin screens.
- Express API: identity, catalog system-of-record, subscriptions, entitlement checks, playback session issuance, playlists, watch progress, upload records and audit log.
- PostgreSQL: authoritative relational data. Express owns writes to the domain tables.
- Redis/BullMQ: available for asynchronous processing queues. Demo queue records are stored in Postgres; Redis is provisioned for queue evolution.
- FastAPI: isolated media metadata/recommendation/processing endpoints. It does not own user or subscription records.
- Local volume: uploads and media samples. Adapter can be replaced with object storage.

## Playback authorization flow
1. Viewer requests `POST /api/playback/start` with content ID and device identifier.
2. Express verifies authentication, published status, current entitlement and device-session limit.
3. A playback session is stored; a short-lived HMAC-signed token is returned.
4. `POST /api/playback/authorize` validates signature/expiry, active session and current subscription again.
5. Expired subscription or revoked session blocks the request; token replay is limited by expiry and session state.

## Media processing flow
Upload route checks role, accepted MIME and size limit, stores the file and creates an asset/job record. Processing service can probe with FFprobe. The demo worker status is represented as a job; real production workers would use durable queue consumers, retry backoff and dead-letter handling.

## Data flow diagram
See `diagrams/architecture.mmd`.
