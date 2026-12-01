#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLUSTER_NAME="${KIND_CLUSTER_NAME:-fiap-ml-kind}"
METALLB_VERSION="${METALLB_VERSION:-v0.14.8}"

log() {
  echo "[INFO] $*"
}

err() {
  echo "[ERROR] $*" >&2
}

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    err "Comando obrigatorio nao encontrado: $1"
    exit 1
  fi
}

detect_pool_range() {
  if [[ -n "${METALLB_POOL_RANGE:-}" ]]; then
    echo "${METALLB_POOL_RANGE}"
    return 0
  fi

  local gateway subnet ip_prefix

  gateway="$(docker network inspect kind -f '{{range .IPAM.Config}}{{if .Gateway}}{{.Gateway}}{{end}}{{end}}' 2>/dev/null || true)"
  if [[ -n "${gateway}" && "${gateway}" != "<no value>" ]]; then
    ip_prefix="$(echo "${gateway}" | awk -F. '{print $1 "." $2 "." $3}')"
    echo "${ip_prefix}.240-${ip_prefix}.250"
    return 0
  fi

  subnet="$(docker network inspect kind -f '{{range .IPAM.Config}}{{if .Subnet}}{{.Subnet}}{{end}}{{end}}' 2>/dev/null || true)"
  if [[ -n "${subnet}" && "${subnet}" != "<no value>" ]]; then
    ip_prefix="$(echo "${subnet}" | awk -F'[./]' '{print $1 "." $2 "." $3}')"
    echo "${ip_prefix}.240-${ip_prefix}.250"
    return 0
  fi

  gateway="$(docker inspect "${CLUSTER_NAME}-control-plane" -f '{{range .NetworkSettings.Networks}}{{if .Gateway}}{{.Gateway}}{{end}}{{end}}' 2>/dev/null || true)"
  if [[ -n "${gateway}" && "${gateway}" != "<no value>" ]]; then
    ip_prefix="$(echo "${gateway}" | awk -F. '{print $1 "." $2 "." $3}')"
    echo "${ip_prefix}.240-${ip_prefix}.250"
    return 0
  fi

  err "Nao foi possivel detectar faixa IP automaticamente."
  err "Defina manualmente: METALLB_POOL_RANGE='172.18.255.200-172.18.255.250' ./setup.sh"
  exit 1
}

write_metallb_config() {
  local pool_range="$1"
  local output_file="${SCRIPT_DIR}/metallb-config.generated.yaml"

  cat > "${output_file}" <<EOF
apiVersion: metallb.io/v1beta1
kind: IPAddressPool
metadata:
  name: kind-pool
  namespace: metallb-system
spec:
  addresses:
    - ${pool_range}
---
apiVersion: metallb.io/v1beta1
kind: L2Advertisement
metadata:
  name: kind-l2
  namespace: metallb-system
spec:
  ipAddressPools:
    - kind-pool
EOF
}

main() {
  require_cmd docker
  require_cmd kubectl
  require_cmd kind

  log "Criando cluster kind '${CLUSTER_NAME}'..."
  kind create cluster --name "${CLUSTER_NAME}" --config "${SCRIPT_DIR}/kind-config.yaml"

  log "Aguardando nos ficarem Ready..."
  kubectl wait --for=condition=Ready nodes --all --timeout=180s

  log "Instalando MetalLB (${METALLB_VERSION})..."
  kubectl apply -f "https://raw.githubusercontent.com/metallb/metallb/${METALLB_VERSION}/config/manifests/metallb-native.yaml"

  log "Aguardando controller do MetalLB..."
  kubectl -n metallb-system rollout status deployment/controller --timeout=180s
  kubectl -n metallb-system rollout status daemonset/speaker --timeout=180s

  local pool_range
  pool_range="$(detect_pool_range)"
  log "Configurando IPAddressPool: ${pool_range}"
  write_metallb_config "${pool_range}"
  kubectl apply -f "${SCRIPT_DIR}/metallb-config.generated.yaml"

  log "Estado final do cluster:"
  kubectl get nodes -o wide
  kubectl get ipaddresspools,l2advertisements -n metallb-system
  log "Concluido. Teste com: kubectl apply -f ${SCRIPT_DIR}/demo-loadbalancer.yaml"
}

main "$@"
