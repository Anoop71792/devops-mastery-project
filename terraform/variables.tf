variable "aws_region" {
  description = "AWS region for the lab resources."
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Project name used in resource names and tags."
  type        = string
  default     = "devops-mastery"
}

variable "environment" {
  description = "Deployment environment; change to staging to demonstrate lifecycle updates."
  type        = string
  default     = "staging"
}

variable "vpc_cidr" {
  description = "CIDR block for the project VPC."
  type        = string
  default     = "10.20.0.0/16"
}

variable "public_subnet_cidr" {
  description = "CIDR block for the public subnet."
  type        = string
  default     = "10.20.1.0/24"
}

variable "availability_zone" {
  description = "Availability zone for the public subnet."
  type        = string
  default     = "ap-south-1a"
}

variable "instance_type" {
  description = "EC2 instance type."
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Optional existing EC2 key pair name. Leave empty to omit SSH key association."
  type        = string
  default     = ""
}

variable "allowed_ssh_cidr" {
  description = "CIDR allowed to SSH to the instance. Restrict this to your public IP."
  type        = string
  default     = "0.0.0.0/0"
}

variable "docker_image" {
  description = "Docker Hub image to run on the provisioned EC2 instance."
  type        = string
  default     = "YOUR_DOCKERHUB_USERNAME/devops-app:latest"
}
