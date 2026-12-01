# Lab 7.3 - Kubernetes e MLOps

Este laboratorio mostra versionamento, comparacao champion/challenger e promocao de modelo.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f model-registry-configmap.yaml
kubectl apply -f champion-deployment.yaml
kubectl apply -f challenger-deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f champion-service.yaml
kubectl apply -f challenger-service.yaml
kubectl get pods -n lab-7-3 -L model_version,track
```

## Comparar modelos

```bash
kubectl run -it --rm debug -n lab-7-3 --image=curlimages/curl:8.8.0 -- \
  sh -lc 'curl -s http://model-champion/ && echo && curl -s http://model-challenger/'
```

## Promover challenger para trafego principal

```bash
kubectl apply -f promote-challenger-service.yaml
kubectl get svc model-service -n lab-7-3 -o yaml
```
