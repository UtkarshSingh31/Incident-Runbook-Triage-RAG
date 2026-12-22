# Database Connection Exhaustion

## Symptoms

Application logs show `SQLSTATE 53300` or `too many connections`; database connection acquisition times out.

## Immediate mitigation

Check active sessions and terminate only confirmed idle application sessions:

```sql
SELECT pid, state, application_name
FROM pg_stat_activity
ORDER BY state, pid;
```

Reduce application concurrency or restart a leaking worker pool:

```bash
kubectl rollout restart deployment/api
```

## Verification

Confirm the API recovers and the database has connection headroom:

```bash
kubectl logs deployment/api --since=5m
```
