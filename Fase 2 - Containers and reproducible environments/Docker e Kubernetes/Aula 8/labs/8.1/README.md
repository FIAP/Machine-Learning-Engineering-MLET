# Lab 8.1 - Estrategias de Deploy de Modelos

Este laboratorio implementa blue-green e canary com opcoes de rollback.

## Aplicar

```bash
kubectl apply -f namespace.yaml
kubectl apply -f deployment-blue.yaml
kubectl apply -f deployment-green.yaml
kubectl apply -f service-stable.yaml
kubectl apply -f service-preview.yaml
kubectl apply -f deployment-canary.yaml
kubectl apply -f service-canary.yaml
kubectl get deploy,svc -n lab-8-1
```

## Troca de trafego blue-green

Promover green para estavel:

```bash
kubectl apply -f switch-stable-to-green.yaml
kubectl get svc model-stable -n lab-8-1 -o yaml
```

Voltar para blue:

```bash
kubectl apply -f switch-stable-to-blue.yaml
```

## Rollback rapido

```bash
kubectl scale deployment/model-green --replicas=0 -n lab-8-1
kubectl scale deployment/model-blue --replicas=2 -n lab-8-1
```

## Canary (avaliacao controlada)

```bash
kubectl get pods -n lab-8-1 -L color,track
kubectl run -it --rm tester -n lab-8-1 --image=curlimages/curl:8.8.0 -- \
  sh -lc 'curl -s http://model-canary/ && echo && curl -s http://model-stable/'
```
