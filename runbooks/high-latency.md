# Runbook: High HTTP Latency (p99)

## 1. Confirm scope (first 2 minutes)

- Check whether latency affects one endpoint, one pod/node, or the whole service.
- Check recent deploys (`kubectl rollout history deployment/<name> -n <ns>`).

## 2. Quick cluster checks

```bash
kubectl get pods -n <ns> -o wide
kubectl top pods -n <ns> --sort-by=cpu
kubectl get events -n <ns> --sort-by=.lastTimestamp | tail -n 20
```

## 3. Common mitigations

- **Bad recent release:** `kubectl rollout undo deployment/<name> -n <ns>` or revert commit in GitOps repo.
- **CPU throttling:** temporarily increase replicas or CPU limits, then inspect profiles.
- **Downstream DB/cache saturation:** inspect connection pool metrics and slow query log before scaling API pods.

## 4. Exit criteria

p99 below SLO target for 15 consecutive minutes, error rate normal, postmortem ticket opened if SEV-1/2.
