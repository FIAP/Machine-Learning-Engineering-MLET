# Lab 8.3 - Monitoramento de Modelos de Machine Learning

Este laboratorio adiciona metricas de inferencia em formato Prometheus (latencia, erro e drift).

## Build e executar

```bash
docker build -t ml-lab-8.3:1.0.0 .
docker run --rm -p 8000:8000 ml-lab-8.3:1.0.0
```

## Gerar carga e inspecionar metricas

```bash
python3 load_test.py --url http://localhost:8000 --requests 500 --sleep-ms 10
curl -s http://localhost:8000/metrics
```

## Aplicar no Kubernetes

```bash
kubectl apply -f namespace.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f alerts-configmap.yaml
```

## Testar dentro do cluster

```bash
kubectl run -it --rm loadgen -n lab-8-3 --image=python:3.12-slim -- \
  sh -lc 'python - <<PY
import json, random, urllib.request
for _ in range(400):
  d=json.dumps({"value": random.uniform(-15,15)}).encode()
  req=urllib.request.Request("http://model-monitoring/predict", data=d, headers={"Content-Type":"application/json"}, method="POST")
  urllib.request.urlopen(req, timeout=3).read()
print("done")
PY'
```

## Integracao com observabilidade (lab 8.2)

A stack de `labs/8.2` faz scrape de `model-monitoring.lab-8-3.svc.cluster.local:80/metrics`.
Depois de gerar carga, abra Prometheus/Grafana e visualize os graficos das consultas recomendadas no README do `8.2`.
