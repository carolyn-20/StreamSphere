# Assessment coverage map

| Assessment | Implementation / evidence | Caveat |
|---|---|---|
| 01 Frontend | Catalog, search, details, player, list, progress, account, subscriptions, admin UI | UI demo content available even without API |
| 02 Backend APIs | Express REST endpoints listed in API docs | Full API requires PostgreSQL |
| 03 Database | SQL schema, constraints, indexes, seed data | No ORM; SQL migration/init used |
| 04 Security | JWT, RBAC, entitlement checks, signed playback tokens | Change demo secrets before deployment |
| 05 Python processing | FastAPI metadata, ffprobe processing, thumbnail endpoint | Actual thumbnail extraction endpoint is illustrative |
| 06 Recommendations | Genre affinity + popularity, cold-start fallback | Simple heuristic, not ML-trained |
| 07 Playback engine | Session expiry, device limits, progress endpoint | Local HTML5 video; token authorization API is separate from media delivery |
| 08 Integrations | local storage, mock checkout, notification note, processing endpoints | No external paid providers configured |
| 09 Docker | Compose UI/API/processing/Postgres/Redis and media volume | Redis is provisioned; persistent job consumer not yet wired |
| 10 Git workflow | Repo conventions, workflow documentation, release notes template | Branch protection is configured on GitHub, not locally |
| 11 CI/CD | GitHub Actions tests/build workflow | Deployment job requires secrets/target |
| 12 Testing | Node unit tests and Python API tests | Full cross-service e2e suite is future work |
| 13 API docs | OpenAPI JSON, Swagger route, Postman collection | Swagger coverage is concise, expand for full production API |
| 14 Deployment | Compose and deployment notes | HTTPS/cloud deployment not performed in this local artifact |
| 15 Incident simulation | `docs/INCIDENT_RUNBOOK.md` scenarios | Simulations documented; no live incident environment |

Critical capstone: subscription entitlement is checked when session starts and again when playback token is authorized. Signed token expires in 5 minutes; sessions expire in 30 minutes. A token is not a media URL and the demo video is publicly served locally, so production-grade media delivery must route through an authorization-aware proxy/CDN.
