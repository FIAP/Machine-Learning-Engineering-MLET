# Lab 3.2 - Versionamento e Gerenciamento de Dependencias

Este laboratorio demonstra versionamento de imagens, tags e reproducibilidade de dependencias.

Arquivos deste lab:
- `app.py`
- `requirements.lock.txt`
- `Dockerfile`
- `docker-compose.yaml`

## Executar

```bash
docker build --build-arg APP_VERSION=1.0.0 -t ml-lab-3.2:1.0.0 .
docker run --rm -p 8000:8000 -e APP_VERSION=1.0.0 ml-lab-3.2:1.0.0
```

## Testar

```bash
curl http://localhost:8000/
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"value": 7}'
```
