# StreamSphere — OTT Streaming Platform

A runnable educational OTT platform covering all 15 Orion assessments. The project uses synthetic demo users/content and sandbox integrations. **It is not production-ready and does not process real payments.**

## Stack
- Next.js App Router, React, TypeScript, CSS
- Express REST API, JWT auth, RBAC, PostgreSQL (`pg`)
- FastAPI/Pydantic processing + recommendation service
- Redis + BullMQ job queue
- Docker Compose, GitHub Actions, Jest/Supertest, pytest, Playwright-ready

## Quick start (Docker)
1. Install Docker Desktop and start it.
2. Copy `.env.example` to `.env` (defaults are demo-only; change secrets before deployment).
3. Run: `docker compose up --build`
4. Open UI: http://localhost:3000
5. API: http://localhost:4000/api/health and Swagger: http://localhost:4000/api/docs
6. Processing service: http://localhost:8001/health

Demo credentials:
- Viewer: `viewer@streamsphere.demo` / `Viewer123!`
- Admin: `admin@streamsphere.demo` / `Admin123!`

Seed content is initialized by `api/src/db/init.sql`. Sample MP4 is included at `assets/demo.mp4`.

## Local development (optional)
- API: `cd api && npm install && npm run dev` (PostgreSQL/Redis must be running; set DATABASE_URL and REDIS_URL)
- UI: `cd web && npm install && npm run dev`
- Processing: `cd processing && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8001`

## Deploy to Render
1. In Render, create a new Blueprint from this repository and select `render.yaml`.
2. Review the services and create the Blueprint. Render builds the web UI, API, processing service, and PostgreSQL database. The web UI, API, and database use free plans; the private processing service uses the Starter plan and may incur charges.
3. The API initializes the schema and demo catalog on startup. The web UI receives the API URL from the API service automatically.

For manually configured native Python services, `.python-version` selects Python 3.12, which has prebuilt wheels for the pinned Pydantic dependencies.

Free web services may sleep when idle, and uploaded media is stored on ephemeral service storage; use persistent storage or object storage before relying on uploads.

## Functional modules
Catalog/search/filter, content detail, HTML5 player, progress sync, playlists, account, subscriptions, admin content CRUD, upload validation, media processing jobs, recommendation endpoint, playback authorization, device/session limits, analytics, health/readiness, OpenAPI, Postman collection, CI workflow.

## Integrations and limitations
- Storage: local volume in this demo; storage adapter is intentionally local. CDN signed URL behavior is represented by short-lived HMAC playback tokens.
- Payment: sandbox/mock checkout; no card data collected and no actual charge.
- Transcoding: FFmpeg worker integration; if FFmpeg isn't installed, job is marked `mock_completed` with clear status. The included demo asset is pre-generated.
- Email: logs a demo notification only.
- Recommendations: content similarity/popularity with cold-start fallback, not a trained ML model.
- Analytics: synthetic/aggregated viewing events.
- Deployment: compose is local/demo. HTTPS, domain, cloud object storage/CDN, managed secrets, monitoring and restore validation require a real deployment environment.

## API overview
See `docs/API.md`, `api/openapi.json`, and `postman/StreamSphere.postman_collection.json`. API responses use `{ success, data, error, requestId }` where applicable. Pagination: `limit` and `offset`.

## Test commands
- API: `cd api && npm test`
- Processing: `cd processing && pytest -q`
- UI: `cd web && npm test` (Jest)
- Compose health checks: `docker compose ps`

## Roles
Viewer, content_editor, media_ops, subscription_support, administrator. Server routes enforce roles. Demo admin is seeded.

## Assessment mapping
See `docs/ASSESSMENT_MAP.md` for mapping of all 15 assessments, implemented features and evidence/limitations.

## Architecture and data flow
See `docs/ARCHITECTURE.md` and `docs/diagrams/architecture.mmd`.

## Security notes
Never use demo credentials/secrets in deployment. Configure strong JWT and playback signing keys, HTTPS, restricted database networking, upload size/type checks, rate limits, secure headers, backups, audit logs and external secret management before production. This learning project uses local/synthetic assets only.
