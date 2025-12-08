# Configure Terraform backend here.
terraform {
  backend "s3" {
    bucket = "your-terraform-state-bucket"
    key    = "agentic-workflow/terraform.tfstate"
    region = "ap-south-1"
  }
}
