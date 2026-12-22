# Kubernetes OOMKilled Container

## Symptoms

Pods restart with `OOMKilled` and exit code `137`; memory usage reaches the container limit.

## Immediate mitigation

Inspect recent events and resource usage:

```bash
kubectl describe pod <pod-name>
kubectl top pod <pod-name>
```

Raise the memory limit temporarily if node capacity permits:

```bash
kubectl set resources deployment/api --limits=memory=1Gi --requests=memory=512Mi
```

## Verification

Wait for the rollout and confirm the pod stays ready:

```bash
kubectl rollout status deployment/api
kubectl get pods
```
