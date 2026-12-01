# kind + MetalLB (LoadBalancer local)

Este guia sobe um cluster `kind` e configura `MetalLB` para suportar `Service` do tipo `LoadBalancer` localmente.

## Pre-requisitos

Na raiz do projeto:

```bash
./scripts/install-prereqs.sh
```

O script instala `docker`, `kubectl`, `kind` e outros utilitarios.

## Subir cluster + MetalLB

```bash
cd infra/kind
chmod +x setup.sh destroy.sh
./setup.sh
```

Variaveis opcionais:

- `KIND_CLUSTER_NAME` (default: `fiap-ml-kind`)
- `METALLB_VERSION` (default: `v0.14.8`)
- `METALLB_POOL_RANGE` (ex.: `172.18.255.200-172.18.255.250`)

Exemplo:

```bash
KIND_CLUSTER_NAME=fiap-demo ./setup.sh
```

Se a deteccao automatica da faixa IP falhar no seu Docker, rode com pool manual:

```bash
METALLB_POOL_RANGE=172.18.255.200-172.18.255.250 ./setup.sh
```

## Validar LoadBalancer

Aplicar exemplo:

```bash
kubectl apply -f demo-loadbalancer.yaml
kubectl get svc lb-demo -w
```

Quando aparecer `EXTERNAL-IP`, teste:

```bash
curl http://<EXTERNAL-IP>
```

## Usar com os labs

Depois que o cluster estiver pronto, carregue imagens locais no kind:

```bash
kind load docker-image ml-lab-5.1:1.0.0 --name fiap-ml-kind
kind load docker-image ml-lab-3.3:1.0.0 --name fiap-ml-kind
kind load docker-image ml-lab-8.3:1.0.0 --name fiap-ml-kind
```

Em seguida aplique os manifests normalmente com `kubectl apply -f ...`.

## Destruir ambiente

```bash
./destroy.sh
```
