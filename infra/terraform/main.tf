# Root Terraform module entrypoint.
terraform {
  required_version = ">= 1.4.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region

  assume_role {
    role_arn = var.deployer_role_arn
  }
}

locals {
  name_prefix = "${var.project}-${var.env}"
  common_tags = {
    Project     = var.project
    Environment = var.env
  }
}

module "vpc" {
  source = "./modules/vpc"

  name_prefix      = local.name_prefix
  common_tags      = local.common_tags
  existing_vpc_id  = var.vpc_id
  private_subnets  = var.private_subnets
  public_subnets   = var.public_subnets
}

module "s3_artifacts" {
  source = "./modules/s3_artifacts"

  name_prefix = local.name_prefix
  common_tags = local.common_tags
}

module "lambda_deployer" {
  source = "./modules/lambda_deployer"

  name_prefix    = local.name_prefix
  common_tags    = local.common_tags
  artifacts_bucket = module.s3_artifacts.bucket_name
}

module "event_ingestion_pipeline" {
  source = "./modules/event_ingestion_pipeline"

  name_prefix        = local.name_prefix
  common_tags        = local.common_tags
  region             = var.region
  vpc_id             = module.vpc.vpc_id
  private_subnet_ids = module.vpc.private_subnet_ids
}
