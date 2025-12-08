# Declare Terraform variables here.
variable "region" {
  type        = string
  description = "AWS region to deploy to"
  default     = "ap-south-1"
}

variable "project" {
  type        = string
  description = "Project name"
  default     = "prompt-agentic"
}

variable "env" {
  type        = string
  description = "Environment name"
  default     = "dev"
}

variable "deployer_role_arn" {
  type        = string
  description = "IAM role ARN assumed by CI/CD to deploy resources"
}

variable "vpc_id" {
  type        = string
  description = "Existing VPC ID if reusing"
  default     = ""
}

variable "private_subnets" {
  type        = list(string)
  description = "List of private subnet IDs"
  default     = []
}

variable "public_subnets" {
  type        = list(string)
  description = "List of public subnet IDs"
  default     = []
}
