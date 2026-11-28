# Incident simulation runbook

## 1. Transcoding job stuck
- Inspect `/api/admin/jobs`, worker logs, asset status and file existence.
- Confirm FFprobe availability and media permissions.
- Requeue only idempotent job types; preserve attempts/error history.
- Add regression test for missing/unsupported asset.

## 2. Playback interruption
- Check playback session expiry, session ended state, device limit and API health.
- Check sample file path and browser network/video errors.
- Verify session can be renewed or a fresh session created.

## 3. Entitlement mismatch
- Inspect subscription status and expiry, plan device limit, content access tier.
- Re-run playback authorization (not just frontend state).
- Ensure old token is denied after expiry/revocation.

## 4. High latency
- Check API health, DB pool, slow queries and request ID logs.
- Use indexes/pagination; avoid loading unbounded catalog rows.
- Redis cache can be introduced for hot catalog data with invalidation.

## 5. Storage outage
- Check volume capacity, permissions and file integrity.
- Do not mark assets ready if storage is unavailable.
- Recover from verified backup; document recovery point/time.

## Evidence template
Date/time, incident ID, symptoms, reproduction, request ID, logs/data inspected, root cause, mitigation, regression test, prevention and owner.
