# Lab 6.2 - ConfigMaps e Secrets para ML

Este laboratorio injeta configuracoes e dados sensiveis em workloads de inferencia.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f configmap.yaml
kubectl apply -f secret.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl get configmap,secret,pods -n lab-6-2
```
