# fiap-ml-docker-examples

Trilha pratica de Docker, Kubernetes e MLOps para aulas de pos-graduacao em Machine Learning.

## Estrutura dos laboratorios por video

- `labs/3.2` - Versionamento de imagens, tags e reproducibilidade.
- `labs/3.3` - Seguranca em containers para workloads de ML.
- `labs/4.1` - Arquitetura do Kubernetes.
- `labs/4.2` - Objetos fundamentais: Pod, ReplicaSet, Deployment e Service.
- `labs/4.3` - Kubernetes para ML: online, batch e pipeline recorrente.
- `labs/5.1` - Containerizacao de modelo de ML.
- `labs/5.2` - Deploy de modelos no Kubernetes com rollout.
- `labs/5.3` - Exposicao de inferencia com ClusterIP, NodePort e LoadBalancer.
- `labs/6.1` - Persistencia com PV e PVC.
- `labs/6.2` - ConfigMaps e Secrets.
- `labs/7.1` - Escalabilidade e HPA.
- `labs/7.2` - CI/CD para build, teste e deploy.
- `labs/7.3` - Kubernetes + MLOps com promocao de modelos.
- `labs/8.1` - Blue-green, canary e rollback.
- `labs/8.2` - Observabilidade de cluster e containers.
- `labs/8.3` - Monitoramento de modelo (latencia, erro, drift simplificado).

## Pre-requisitos

- Docker e Docker Compose instalados.
- Cluster Kubernetes local (kind, minikube ou Docker Desktop Kubernetes).
- `kubectl` configurado para o cluster local.

## Infra local com IaC (Minikube)

Para subir um cluster local com Terraform + Minikube e instalar pre-requisitos em macOS/Ubuntu:

- guia: `infra/minikube/README.md`
- bootstrap: `./scripts/install-prereqs.sh`

## Cluster local com kind + MetalLB

Para demonstrar `Service type=LoadBalancer` localmente usando IP externo:

- guia: `infra/kind/README.md`
- bootstrap: `./scripts/install-prereqs.sh`

## Imagens base usadas nos labs

Alguns labs Kubernetes referenciam imagens locais construidas em labs anteriores:

```bash
cd labs/5.1 && docker build -t ml-lab-5.1:1.0.0 .
cd ../3.3 && docker build -t ml-lab-3.3:1.0.0 .
cd ../8.3 && docker build -t ml-lab-8.3:1.0.0 .
```

Se estiver usando kind, carregue as imagens no cluster:

```bash
kind load docker-image ml-lab-5.1:1.0.0
kind load docker-image ml-lab-3.3:1.0.0
kind load docker-image ml-lab-8.3:1.0.0
```

## CI/CD

Pipeline didatico criado em `.github/workflows/ml-lab-ci-cd.yaml` para:

- build e teste da aplicacao;
- publicacao de imagem no GHCR;
- deploy no Kubernetes (ajustando contexto e credenciais).

## Como usar

Entre na pasta do video e siga os comandos do `README.md` local:

```bash
cd labs/5.2
kubectl apply -f namespace.yaml
```

Guia completo de validacao e visualizacao de graficos:

- `labs/ROTEIRO_TESTES_7_2_A_8_3.md`