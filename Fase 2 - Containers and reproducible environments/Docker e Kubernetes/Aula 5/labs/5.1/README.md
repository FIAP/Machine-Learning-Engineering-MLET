# Lab 5.1 - Containerizando um Modelo de Machine Learning

Este laboratorio empacota um modelo simples de regressao linear em uma imagem de inferencia.

## Executar

```bash
docker build -t ml-lab-5.1:1.0.0 .
docker run --rm -p 8000:8000 ml-lab-5.1:1.0.0
```

## Testar

```bash
curl http://localhost:8000/
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"value": 7}'
```
