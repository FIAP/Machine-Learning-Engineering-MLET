# Lab 5.2 - Deploy de Modelos de ML no Kubernetes

Este laboratorio aplica manifests para deploy versionado de modelo com rollout controlado.

## Aplicar v1

```bash
kubectl apply -f namespace.yaml
kubectl apply -f deployment-v1.yaml
kubectl apply -f service.yaml
kubectl get pods -n lab-5-2 -L version
```

## Atualizar para v2 (rolling update)

```bash
kubectl apply -f deployment-v2.yaml
kubectl rollout status deployment/model-api -n lab-5-2
```
