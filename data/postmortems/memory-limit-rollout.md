# Postmortem: Memory Limit Regression

## Impact

The API deployment repeatedly restarted with `OOMKilled` and exit code `137` after a release increased in-memory cache usage.

## Root cause

The cache limit was not included in the release capacity review, and container memory requests and limits remained unchanged.

## Resolution

Rolled back the release, then raised the memory limit while a bounded cache configuration was prepared:

```bash
kubectl rollout undo deployment/api
kubectl set resources deployment/api --limits=memory=1Gi --requests=memory=512Mi
```

## Prevention

Include peak cache memory in load testing and alert on sustained container memory growth.
