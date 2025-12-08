# Event ingestion pipeline module placeholder.
variable "name_prefix" {
  type = string
}

variable "common_tags" {
  type = map(string)
}

variable "region" {
  type = string
}

variable "vpc_id" {
  type = string
}

variable "private_subnet_ids" {
  type = list(string)
}

resource "aws_kinesis_stream" "events" {
  name             = "${var.name_prefix}-events"
  shard_count      = 1
  retention_period = 24

  tags = var.common_tags
}

output "kinesis_stream_name" {
  value = aws_kinesis_stream.events.name
}
