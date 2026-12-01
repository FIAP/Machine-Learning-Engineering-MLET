variable "cluster_name" {
  description = "Nome do profile/cluster Minikube."
  type        = string
  default     = "fiap-ml-local"
}

variable "kubernetes_version" {
  description = "Versao do Kubernetes no Minikube."
  type        = string
  default     = "v1.30.2"

  validation {
    condition     = can(regex("^v[0-9]+\\.[0-9]+\\.[0-9]+$", var.kubernetes_version))
    error_message = "Use formato vMajor.Minor.Patch (ex.: v1.30.2)."
  }
}

variable "driver" {
  description = "Driver do Minikube (docker recomendado para macOS e Ubuntu)."
  type        = string
  default     = "docker"
}

variable "cpus" {
  description = "Quantidade de CPUs alocadas para o cluster."
  type        = number
  default     = 2
}

variable "memory" {
  description = "Memoria alocada para o cluster (ex.: 4096mb ou 4g)."
  type        = string
  default     = "4096mb"
}

variable "nodes" {
  description = "Quantidade de nos do cluster."
  type        = number
  default     = 1
}

variable "addons" {
  description = "Add-ons Minikube habilitados no start."
  type        = set(string)
  default = [
    "default-storageclass",
    "storage-provisioner"
  ]
}
