# Lab 6.1 - Persistencia de Dados em Kubernetes

Este laboratorio demonstra PV, PVC e montagem de volume para dados e modelos.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f persistent-volume.yaml
kubectl apply -f persistent-volume-claim.yaml
kubectl apply -f deployment.yaml
kubectl get pv,pvc -n lab-6-1
```
