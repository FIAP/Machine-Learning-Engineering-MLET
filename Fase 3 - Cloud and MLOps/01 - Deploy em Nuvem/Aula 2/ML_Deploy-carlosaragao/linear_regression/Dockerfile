FROM python:3.12-slim

WORKDIR /app

# Instala dependências primeiro (aproveita cache)
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copia código e artefatos
COPY predict_api.py /app/predict_api.py
COPY artifacts/ /app/artifacts/

# Porta da API
EXPOSE 8000

# Sobe exatamente como no local
CMD ["uvicorn", "predict_api:app", "--host", "0.0.0.0", "--port", "8000"]