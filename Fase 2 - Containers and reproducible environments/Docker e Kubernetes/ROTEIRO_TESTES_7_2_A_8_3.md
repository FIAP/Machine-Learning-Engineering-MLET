# Roteiro de Testes - Labs 7.2 a 8.3

Este roteiro cobre validacao tecnica e demonstracao visual de metricas em graficos.

## 0) Pre-requisitos

- Cluster Kubernetes ativo.
- Imagens locais disponiveis:

```bash
cd labs/5.1 && docker build -t ml-lab-5.1:1.0.0 .
cd ../8.3 && docker build -t ml-lab-8.3:1.0.0 .
```

Se estiver usando kind:

```bash
kind load docker-image ml-lab-5.1:1.0.0
kind load docker-image ml-lab-8.3:1.0.0
```

## 1) Lab 7.2 - CI/CD e smoke test

```bash
cd labs/7.2
kubectl apply -f namespace.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f smoke-test-job.yaml
kubectl logs -n lab-7-2 job/cicd-inference-smoke-test
```

Resultado esperado: log com `smoke-test: ok`.

## 2) Lab 7.3 - Champion/Challenger e promocao

```bash
cd ../7.3
kubectl apply -f namespace.yaml
kubectl apply -f champion-deployment.yaml
kubectl apply -f challenger-deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f champion-service.yaml
kubectl apply -f challenger-service.yaml
kubectl get pods -n lab-7-3 -L model_version,track
```

Promocao de challenger:

```bash
kubectl apply -f promote-challenger-service.yaml
kubectl get svc model-service -n lab-7-3 -o yaml
```

## 3) Lab 8.1 - Blue/Green e Canary

```bash
cd ../8.1
kubectl apply -f namespace.yaml
kubectl apply -f deployment-blue.yaml
kubectl apply -f deployment-green.yaml
kubectl apply -f service-stable.yaml
kubectl apply -f deployment-canary.yaml
kubectl apply -f service-canary.yaml
kubectl get deploy,svc -n lab-8-1
```

Troca de trafego:

```bash
kubectl apply -f switch-stable-to-green.yaml
kubectl apply -f switch-stable-to-blue.yaml
```

## 4) Labs 8.2 + 8.3 - Observabilidade e graficos

Aplicar observabilidade:

```bash
cd ../8.2
kubectl apply -f namespace.yaml
kubectl apply -f prometheus-configmap.yaml
kubectl apply -f prometheus-deployment.yaml
kubectl apply -f prometheus-service.yaml
kubectl apply -f loki-deployment.yaml
kubectl apply -f loki-service.yaml
kubectl apply -f grafana-datasource-configmap.yaml
kubectl apply -f grafana-dashboard-provider-configmap.yaml
kubectl apply -f grafana-dashboard-configmap.yaml
kubectl apply -f grafana-deployment.yaml
kubectl apply -f grafana-service.yaml
```

Aplicar app monitorada:

```bash
cd ../8.3
kubectl apply -f namespace.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f alerts-configmap.yaml
```

Gerar carga:

```bash
kubectl run -it --rm loadgen -n lab-8-3 --image=python:3.12-slim -- \
  sh -lc 'python - <<PY
import json, random, urllib.request
for _ in range(1200):
  d=json.dumps({"value": random.uniform(-20,20)}).encode()
  req=urllib.request.Request("http://model-monitoring/predict", data=d, headers={"Content-Type":"application/json"}, method="POST")
  urllib.request.urlopen(req, timeout=3).read()
print("done")
PY'
```

Port-forward para visualizacao:

```bash
kubectl port-forward -n lab-8-2 svc/prometheus 9090:9090
kubectl port-forward -n lab-8-2 svc/grafana 3000:3000
```

Prometheus Graph (http://localhost:9090/graph):

- `rate(model_requests_total[1m])` - throughput.
- `rate(model_errors_total[5m])` - taxa de erro.
- `histogram_quantile(0.95, sum(rate(model_inference_latency_seconds_bucket[5m])) by (le))` - latencia p95.
- `increase(model_drift_events_total[10m])` - eventos de drift.

Grafana (http://localhost:3000, admin/admin):

1. Abrir `Dashboards`.
2. Selecionar `ML Monitoring - Lab 8.3` (provisionado automaticamente).
3. Validar os 4 paineis com dados ao vivo apos gerar carga.

## 5) Checklist de aceite para gravacao

- CI/CD com smoke test executado (`7.2`).
- Promocao champion/challenger demonstrada (`7.3`).
- Swap blue/green e canary validados (`8.1`).
- Graficos ao vivo de requests, erros, latencia e drift (`8.2/8.3`).
