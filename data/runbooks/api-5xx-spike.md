# API 5xx Error Spike

## Symptoms

The gateway reports elevated HTTP `500`, `502`, or `503` responses and clients see failed requests.

## Immediate mitigation

Check service endpoints, recent rollout status, and application errors:

```bash
kubectl get endpoints api
kubectl rollout status deployment/api
kubectl logs deployment/api --since=10m
```

If the spike started with the latest release, roll back:

```bash
kubectl rollout undo deployment/api
```

## Verification

Confirm error rates fall and the deployment is healthy:

```bash
kubectl get deployment api
kubectl get pods -l app=api
```
