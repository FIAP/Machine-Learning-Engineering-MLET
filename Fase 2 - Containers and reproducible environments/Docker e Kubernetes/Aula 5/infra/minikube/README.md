# IaC local com Terraform + Minikube

Este guia provisiona um cluster Kubernetes local com Minikube usando Terraform.

## Pre-requisitos

Use o script de bootstrap na raiz do projeto:

```bash
./scripts/install-prereqs.sh
```

O script cobre:

- macOS (Homebrew)
- Ubuntu (apt + repositorios oficiais)

Pacotes instalados:

- Docker
- kubectl
- Minikube
- Terraform

## Provisionamento do cluster

Entre na pasta de infraestrutura:

```bash
cd infra/minikube
```

Opcionalmente copie o arquivo de exemplo:

```bash
cp terraform.tfvars.example terraform.tfvars
```

Defina `kubernetes_version` no formato `vMajor.Minor.Patch` (ex.: `v1.30.2`).

Inicialize e aplique:

```bash
terraform init
terraform plan
terraform apply -auto-approve
```

## Validacao

Verifique o contexto ativo e o no do cluster:

```bash
kubectl config current-context
kubectl get nodes
```

Verifique o status do Minikube:

```bash
minikube profile list
minikube status -p fiap-ml-local
```

Se o contexto nao estiver apontando para o Minikube:

```bash
kubectl config use-context minikube
```

## Tear down

Para destruir o cluster provisionado:

```bash
terraform destroy -auto-approve
```

## Proximos passos

Com o cluster pronto, aplique os manifests dos labs, por exemplo:

```bash
cd ../../labs/5.2
kubectl apply -f namespace.yaml
kubectl apply -f deployment-v1.yaml
kubectl apply -f service.yaml
```
