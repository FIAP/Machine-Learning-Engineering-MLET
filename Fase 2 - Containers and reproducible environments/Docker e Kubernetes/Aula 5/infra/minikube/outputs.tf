output "cluster_name" {
  description = "Nome do cluster Minikube criado."
  value       = minikube_cluster.local.cluster_name
}

output "host" {
  description = "Endpoint da API Kubernetes do cluster."
  value       = minikube_cluster.local.host
}

output "kubectl_context_hint" {
  description = "Contexto esperado para uso do kubectl."
  value       = "minikube"
}
