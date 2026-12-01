# Lab 7.1 - Escalabilidade e Auto Scaling de Inferencia

Este laboratorio aplica requests/limits e HPA para escalar servico de inferencia.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f hpa.yaml
kubectl get hpa -n lab-7-1
```
