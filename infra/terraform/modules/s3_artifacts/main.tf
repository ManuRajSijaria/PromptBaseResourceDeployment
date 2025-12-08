# S3 artifacts module placeholder.
variable "name_prefix" {
  type = string
}

variable "common_tags" {
  type = map(string)
}

resource "aws_s3_bucket" "artifacts" {
  bucket = "${var.name_prefix}-artifacts"

  tags = merge(var.common_tags, {
    Name = "${var.name_prefix}-artifacts"
  })
}

resource "aws_s3_bucket_public_access_block" "this" {
  bucket                  = aws_s3_bucket.artifacts.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

output "bucket_name" {
  value = aws_s3_bucket.artifacts.bucket
}
