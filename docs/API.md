# API quick reference

Base URL: `http://localhost:4000/api`

| Method | Route | Auth | Description |
|---|---|---|---|
| GET | `/health`, `/ready` | No | health/readiness |
| POST | `/auth/login` | No | sign in and receive JWT |
| GET | `/auth/me` | JWT | current identity |
| GET | `/catalog?q=&genre=&tier=&limit=&offset=` | No | browse/filter |
| GET | `/catalog/:id` | No | title detail |
| GET | `/genres` | No | genres |
| POST | `/admin/content` | editor/admin | create title |
| PUT | `/admin/content/:id` | editor/admin | update title |
| DELETE | `/admin/content/:id` | admin | archive title |
| POST | `/admin/upload` | editor/media_ops/admin | upload file; multipart `file` |
| GET | `/admin/jobs` | editor/media_ops/admin | processing jobs |
| POST | `/playback/start` | JWT | entitlement check/session/token |
| POST | `/playback/authorize` | playback token | token/session/entitlement recheck |
| POST | `/playback/stop` | JWT | end session |
| PUT | `/progress/:contentId` | JWT | save playback progress |
| GET | `/progress` | JWT | watch history |
| GET | `/plans` | No | plans |
| GET | `/subscriptions/me` | JWT | current plan |
| POST | `/subscriptions/checkout` | JWT | demo plan activation |
| POST | `/subscriptions/cancel` | JWT | cancel current subscription |
| GET/POST | `/playlists` | JWT | list/create playlists |
| POST | `/playlists/:id/items` | JWT | add item |
| GET | `/playlists/:id/items` | JWT | list items |
| DELETE | `/playlists/:id/items/:contentId` | JWT | remove item |
| GET | `/analytics` | admin/ops/support | aggregated analytics |
| GET | `/admin/users` | admin/support | user list |
| GET | `/admin/audit` | admin | audit trail |
| GET | `/recommendations/:userId` | No (demo) | recommendation fallback |

Swagger UI: `/api/swagger`
