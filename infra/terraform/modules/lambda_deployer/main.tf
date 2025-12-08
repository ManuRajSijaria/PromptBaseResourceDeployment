# Lambda deployer module placeholder.
variable "name_prefix" {
  type = string
}

variable "common_tags" {
  type = map(string)
}

variable "artifacts_bucket" {
  type = string
}

data "aws_iam_policy_document" "lambda_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    effect  = "Allow"

    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "lambda_role" {
  name               = "${var.name_prefix}-lambda-deployer-role"
  assume_role_policy = data.aws_iam_policy_document.lambda_assume.json

  tags = var.common_tags
}

resource "aws_iam_role_policy_attachment" "lambda_basic" {
  role       = aws_iam_role.lambda_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Adjust policy to allow limited terraform actions if you use Lambda as deployer
resource "aws_iam_role_policy" "lambda_custom" {
  name = "${var.name_prefix}-lambda-deployer-policy"
  role = aws_iam_role.lambda_role.id

  policy = jsonencode({
    Version = "2012-10-17",
    Statement = [
      {
        Action = [
          "s3:GetObject",
          "s3:PutObject",
          "s3:ListBucket"
        ],
        Effect   = "Allow",
        Resource = [
          "arn:aws:s3:::${var.artifacts_bucket}",
          "arn:aws:s3:::${var.artifacts_bucket}/*"
        ]
      }
    ]
  })
}

resource "aws_lambda_function" "deployer" {
  function_name = "${var.name_prefix}-lambda-deployer"
  role          = aws_iam_role.lambda_role.arn
  runtime       = "python3.11"
  handler       = "lambda_handler.lambda_handler"
  filename      = "lambda_deployer_package.zip" # built in CI

  environment {
    variables = {
      ARTIFACT_BUCKET = var.artifacts_bucket
    }
  }

  tags = var.common_tags

  depends_on = [
    aws_iam_role_policy_attachment.lambda_basic,
    aws_iam_role_policy.lambda_custom
  ]
}

output "lambda_name" {
  value = aws_lambda_function.deployer.function_name
}
