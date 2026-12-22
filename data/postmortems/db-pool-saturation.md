# Postmortem: Database Pool Saturation

## Impact

API requests returned `503` while the PostgreSQL connection pool was exhausted. Database errors included `SQLSTATE 53300`.

## Root cause

A worker code path did not release connections after request timeouts, causing idle sessions to accumulate.

## Resolution

Restarted the affected deployment and reduced worker concurrency while a connection cleanup fix was rolled out:

```bash
kubectl rollout restart deployment/api
kubectl set env deployment/api WORKER_CONCURRENCY=8
```

## Prevention

Alert on pool utilization and validate connection release on timeout paths.
