# Lab 7.2 - CI/CD para Aplicacoes Containerizadas de ML

Este laboratorio traz uma esteira completa: CI, CD, deploy remoto e smoke test de inferencia.

## Pipelines de exemplo (GitHub Actions)

Arquivos em `workflows/`:

- `lab-7-2-ci.yaml`:
  - instala dependencias Python;
  - valida o codigo com `compileall`;
  - executa treino (`train.py`);
  - build Docker sem push.
- `lab-7-2-cd.yaml`:
  - build e push no GHCR;
  - renderiza `deployment-ghcr.yaml` com imagem versionada;
  - aplica manifests no cluster e valida rollout.

## Secrets para deploy automatizado

- `KUBE_CONFIG`: kubeconfig em base64.

macOS:

```bash
base64 -i ~/.kube/config | pbcopy
```

Linux:

```bash
base64 -w 0 ~/.kube/config
```

## Manifestos e recursos

- `namespace.yaml`
- `deployment.yaml` (imagem local para laboratorio)
- `deployment-ghcr.yaml` (template remoto com `IMAGE_PLACEHOLDER`)
- `service.yaml`
- `smoke-test-job.yaml` (teste de health e predict dentro do cluster)
- `kustomization.yaml`

## Execucao local (sem CI/CD)

```bash
kubectl apply -f namespace.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f smoke-test-job.yaml
kubectl logs -n lab-7-2 job/cicd-inference-smoke-test
```

## Simular deploy remoto manual

```bash
IMAGE=ghcr.io/<owner>/ml-lab-5-1:latest
sed "s|IMAGE_PLACEHOLDER|${IMAGE}|g" deployment-ghcr.yaml | kubectl apply -f -
kubectl rollout status deployment/cicd-inference -n lab-7-2
```
