terraform {
  required_version = ">= 1.5.0"

  required_providers {
    minikube = {
      source  = "scott-the-programmer/minikube"
      version = ">= 0.5.0"
    }
  }
}

provider "minikube" {
  kubernetes_version = var.kubernetes_version
}

resource "minikube_cluster" "local" {
  cluster_name = var.cluster_name
  driver       = var.driver

  cpus   = tostring(var.cpus)
  memory = var.memory
  nodes  = var.nodes

  addons = var.addons
}
