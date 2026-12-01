# Lab 3.3 - Seguranca em Containers para ML

Este laboratorio demonstra usuario nao-root, boas praticas e uso de secrets.

Arquivos deste lab:
- `app.py`
- `requirements.txt`
- `Dockerfile`
- `secret.example.env`

## Executar

```bash
cp secret.example.env .env
docker build -t ml-lab-3.3:1.0.0 .
docker run --rm -p 8000:8000 --env-file .env ml-lab-3.3:1.0.0
```

## Testar

```bash
curl http://localhost:8000/
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d '{"value": 7, "api_key": "troque-esta-chave"}'
```
