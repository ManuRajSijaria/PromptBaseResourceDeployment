# VPC module placeholder.
variable "create_vpc" {
  type        = bool
  description = "Whether to create a new VPC or reuse existing_vpc_id"
  default     = true
}

variable "existing_vpc_id" {
  type        = string
  description = "Existing VPC ID"
  default     = ""
}

variable "name_prefix" {
  type = string
}

variable "common_tags" {
  type = map(string)
}

variable "private_subnets" {
  type    = list(string)
  default = []
}

variable "public_subnets" {
  type    = list(string)
  default = []
}

locals {
  use_existing = !var.create_vpc && var.existing_vpc_id != ""
}

resource "aws_vpc" "this" {
  count             = local.use_existing ? 0 : 1
  cidr_block        = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = merge(var.common_tags, {
    Name = "${var.name_prefix}-vpc"
  })
}

output "vpc_id" {
  value = local.use_existing ? var.existing_vpc_id : aws_vpc.this[0].id
}

output "private_subnet_ids" {
  value = var.private_subnets
}

output "public_subnet_ids" {
  value = var.public_subnets
}
