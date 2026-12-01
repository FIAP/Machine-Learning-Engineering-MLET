# Lab 8.2 - Monitoramento de Containers e Clusters

Este laboratorio inclui stack de observabilidade com Prometheus, Loki e Grafana.

## Aplicar

```bash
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
kubectl get pods,svc,configmap -n lab-8-2
```

## Acessar interfaces

```bash
kubectl port-forward -n lab-8-2 svc/prometheus 9090:9090
kubectl port-forward -n lab-8-2 svc/grafana 3000:3000
```

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)

## Dashboard provisionado

Ao iniciar o Grafana, o dashboard `ML Monitoring - Lab 8.3` e carregado automaticamente.

No Grafana:

1. Acesse `Dashboards`.
2. Abra `ML Monitoring - Lab 8.3`.
3. Confirme os 4 paineis: throughput, error rate, latency p95 e drift events.

## Consultas de metricas usadas no dashboard

No Prometheus (aba Graph):

- `rate(model_requests_total[1m])`
- `rate(model_errors_total[5m])`
- `histogram_quantile(0.95, sum(rate(model_inference_latency_seconds_bucket[5m])) by (le))`
- `increase(model_drift_events_total[10m])`

## Checklist rapido de validacao

- Stack do `8.2` aplicada sem erro.
- App do `8.3` aplicada sem erro.
- Carga gerada no endpoint `/predict`.
- Dashboard `ML Monitoring - Lab 8.3` visivel no Grafana.
- Paineis exibindo dados de requests, erros, latencia p95 e drift.
