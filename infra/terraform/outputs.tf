# Declare Terraform outputs here.
output "artifacts_bucket" {
  value = module.s3_artifacts.bucket_name
}

output "lambda_deployer_name" {
  value = module.lambda_deployer.lambda_name
}
