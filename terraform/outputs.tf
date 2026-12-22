output "vpc_id" {
  description = "ID of the created VPC."
  value       = module.app_infrastructure.vpc_id
}

output "instance_id" {
  description = "ID of the application EC2 instance."
  value       = module.app_infrastructure.instance_id
}

output "instance_public_ip" {
  description = "Public IPv4 address of the application EC2 instance."
  value       = module.app_infrastructure.instance_public_ip
}

output "app_url" {
  description = "Application URL."
  value       = "http://${module.app_infrastructure.instance_public_ip}"
}
