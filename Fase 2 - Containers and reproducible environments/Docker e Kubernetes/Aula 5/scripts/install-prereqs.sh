#!/usr/bin/env bash

set -euo pipefail

log() {
  echo "[INFO] $*"
}

warn() {
  echo "[WARN] $*"
}

err() {
  echo "[ERROR] $*" >&2
}

command_exists() {
  command -v "$1" >/dev/null 2>&1
}

require_sudo() {
  if [[ "${EUID}" -ne 0 ]]; then
    if ! command_exists sudo; then
      err "Este script precisa de sudo para instalar pacotes."
      exit 1
    fi
  fi
}

install_macos() {
  if ! command_exists brew; then
    err "Homebrew nao encontrado. Instale primeiro: https://brew.sh/"
    exit 1
  fi

  log "Atualizando Homebrew..."
  brew update

  log "Instalando kubectl, minikube, kind e terraform..."
  brew install kubectl minikube kind terraform

  if ! command_exists docker; then
    log "Instalando Docker Desktop (cask)..."
    brew install --cask docker || warn "Falha ao instalar Docker Desktop automaticamente."
  else
    log "Docker CLI ja encontrada."
  fi

  warn "No macOS, garanta que o Docker Desktop esteja aberto antes de iniciar o Minikube com driver docker."
}

install_ubuntu() {
  require_sudo

  local sudo_cmd=""
  if [[ "${EUID}" -ne 0 ]]; then
    sudo_cmd="sudo"
  fi

  log "Atualizando indice de pacotes..."
  ${sudo_cmd} apt-get update -y
  ${sudo_cmd} apt-get install -y ca-certificates curl gpg lsb-release apt-transport-https software-properties-common

  log "Configurando repositorio oficial do Docker..."
  ${sudo_cmd} install -m 0755 -d /etc/apt/keyrings
  curl -fsSL https://download.docker.com/linux/ubuntu/gpg | ${sudo_cmd} gpg --dearmor -o /etc/apt/keyrings/docker.gpg
  ${sudo_cmd} chmod a+r /etc/apt/keyrings/docker.gpg
  echo \
    "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
    $(. /etc/os-release && echo "${VERSION_CODENAME}") stable" | \
    ${sudo_cmd} tee /etc/apt/sources.list.d/docker.list >/dev/null

  log "Configurando repositorio oficial do Kubernetes (kubectl)..."
  curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.30/deb/Release.key | ${sudo_cmd} gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
  ${sudo_cmd} chmod 644 /etc/apt/keyrings/kubernetes-apt-keyring.gpg
  echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.30/deb/ /" | \
    ${sudo_cmd} tee /etc/apt/sources.list.d/kubernetes.list >/dev/null

  log "Configurando repositorio oficial da HashiCorp (terraform)..."
  curl -fsSL https://apt.releases.hashicorp.com/gpg | ${sudo_cmd} gpg --dearmor -o /etc/apt/keyrings/hashicorp-archive-keyring.gpg
  ${sudo_cmd} chmod 644 /etc/apt/keyrings/hashicorp-archive-keyring.gpg
  echo "deb [signed-by=/etc/apt/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | \
    ${sudo_cmd} tee /etc/apt/sources.list.d/hashicorp.list >/dev/null

  local arch
  arch="$(dpkg --print-architecture)"

  local minikube_pkg_arch=""
  case "${arch}" in
    amd64)
      minikube_pkg_arch="amd64"
      ;;
    arm64)
      minikube_pkg_arch="arm64"
      ;;
    *)
      err "Arquitetura Ubuntu nao suportada para instalacao automatica do Minikube: ${arch}"
      exit 1
      ;;
  esac

  log "Baixando pacote oficial do Minikube para ${minikube_pkg_arch}..."
  curl -fsSL "https://storage.googleapis.com/minikube/releases/latest/minikube_latest_${minikube_pkg_arch}.deb" -o "/tmp/minikube_latest_${minikube_pkg_arch}.deb"

  log "Instalando docker, kubectl, terraform e minikube..."
  ${sudo_cmd} apt-get update -y
  ${sudo_cmd} apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin kubectl terraform
  ${sudo_cmd} dpkg -i "/tmp/minikube_latest_${minikube_pkg_arch}.deb"
  rm -f "/tmp/minikube_latest_${minikube_pkg_arch}.deb"

  log "Instalando kind..."
  curl -fsSL "https://kind.sigs.k8s.io/dl/latest/kind-linux-${minikube_pkg_arch}" -o /tmp/kind
  chmod +x /tmp/kind
  ${sudo_cmd} mv /tmp/kind /usr/local/bin/kind

  if [[ "${EUID}" -ne 0 ]]; then
    if id -nG "${USER}" | tr ' ' '\n' | grep -x "docker" >/dev/null 2>&1; then
      log "Usuario ${USER} ja pertence ao grupo docker."
    else
      log "Adicionando ${USER} ao grupo docker..."
      ${sudo_cmd} usermod -aG docker "${USER}"
      warn "Efetue logout/login para aplicar o grupo docker."
    fi
  fi
}

validate_tools() {
  log "Validando instalacoes..."

  if command_exists docker; then
    docker --version || warn "Docker instalado, mas indisponivel no momento."
  else
    warn "docker nao encontrado."
  fi

  if command_exists kubectl; then
    kubectl version --client || warn "kubectl encontrado, mas nao respondeu como esperado."
  else
    warn "kubectl nao encontrado."
  fi

  if command_exists minikube; then
    minikube version || warn "minikube encontrado, mas nao respondeu como esperado."
  else
    warn "minikube nao encontrado."
  fi

  if command_exists kind; then
    kind version || warn "kind encontrado, mas nao respondeu como esperado."
  else
    warn "kind nao encontrado."
  fi

  if command_exists terraform; then
    terraform -version || warn "terraform encontrado, mas nao respondeu como esperado."
  else
    warn "terraform nao encontrado."
  fi
}

main() {
  case "$(uname -s)" in
    Darwin)
      log "Sistema detectado: macOS"
      install_macos
      ;;
    Linux)
      if [[ -f /etc/os-release ]] && grep -q '^ID=ubuntu$' /etc/os-release; then
        log "Sistema detectado: Ubuntu"
        install_ubuntu
      else
        err "Linux suportado somente para Ubuntu neste script."
        exit 1
      fi
      ;;
    *)
      err "Sistema operacional nao suportado: $(uname -s)"
      exit 1
      ;;
  esac

  validate_tools
  log "Bootstrap concluido."
}

main "$@"
