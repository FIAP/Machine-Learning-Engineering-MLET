#!/usr/bin/env bash

set -euo pipefail

CLUSTER_NAME="${KIND_CLUSTER_NAME:-fiap-ml-kind}"

echo "[INFO] Deletando cluster kind '${CLUSTER_NAME}'..."
kind delete cluster --name "${CLUSTER_NAME}"
echo "[INFO] Cluster removido."
