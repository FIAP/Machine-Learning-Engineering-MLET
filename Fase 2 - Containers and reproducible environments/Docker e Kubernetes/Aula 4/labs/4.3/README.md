# Lab 4.3 - Kubernetes para ML Engineering

Este laboratorio compara inferencia online com processamento batch e pipeline recorrente.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f online-deployment.yaml
kubectl apply -f online-service.yaml
kubectl apply -f batch-job.yaml
kubectl apply -f pipeline-cronjob.yaml
kubectl get all -n lab-4-3
```
