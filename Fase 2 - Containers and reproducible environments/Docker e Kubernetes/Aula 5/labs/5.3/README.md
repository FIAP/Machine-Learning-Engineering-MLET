# Lab 5.3 - Expondo Servicos de Inferencia

Este laboratorio compara exposicao por ClusterIP, NodePort e LoadBalancer.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service-clusterip.yaml
kubectl apply -f service-nodeport.yaml
kubectl apply -f service-loadbalancer.yaml
kubectl get svc -n lab-5-3
```
