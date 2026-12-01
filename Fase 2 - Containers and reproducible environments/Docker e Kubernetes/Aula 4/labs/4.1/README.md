# Lab 4.1 - Arquitetura do Kubernetes

Este laboratorio organiza manifests que representam componentes fundamentais da plataforma Kubernetes.

Arquivos deste lab:
- `namespace.yaml`
- `control-plane-configmap.yaml`
- `node-overview-pod.yaml`

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f control-plane-configmap.yaml
kubectl apply -f node-overview-pod.yaml
kubectl get all -n lab-4-1
```
