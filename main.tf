provider "aws" {
  region = "ap-south-1"
}

resource "aws_s3_bucket" "ecommerce_assets" {
  bucket = "ecommerce-secure-assets-bucket"
}

# Checkov will verify that encryption is enabled
resource "aws_s3_bucket_server_side_encryption_configuration" "assets_encryption" {
  bucket = aws_s3_bucket.ecommerce_assets.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# Checkov will verify that public access is blocked
resource "aws_s3_bucket_public_access_block" "assets_block" {
  bucket                  = aws_s3_bucket.ecommerce_assets.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Enable logging
resource "aws_s3_bucket_logging" "assets_logging" {
  bucket = aws_s3_bucket.ecommerce_assets.id

  target_bucket = aws_s3_bucket.ecommerce_assets.id
  target_prefix = "log/"
}

# Enforce HTTPS-only access
resource "aws_s3_bucket_policy" "assets_policy" {
  bucket = aws_s3_bucket.ecommerce_assets.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid    = "EnforceHTTPSOnly"
        Effect = "Deny"
        Principal = "*"
        Action = "s3:*"
        Resource = [
          aws_s3_bucket.ecommerce_assets.arn,
          "${aws_s3_bucket.ecommerce_assets.arn}/*"
        ]
        Condition = {
          Bool = {
            "aws:SecureTransport" = "false"
          }
        }
      }
    ]
  })
}