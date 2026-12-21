# Production bootstrap has no aliases and cannot serve content. Only attach the
# approved www name after ACM issuance. Keep the release unset until promotion.
variable "attach_domains" {
  type    = bool
  default = false
}
variable "approved_release" {
  type = object({
    id              = string
    manifest_sha256 = string
    config_sha256   = string
  })
  default = null
  validation {
    condition = var.approved_release == null ? true : (
      can(regex("^[0-9]{14}-[a-f0-9]{16}$", var.approved_release.id)) &&
      can(regex("^[a-f0-9]{64}$", var.approved_release.manifest_sha256))
    )
    error_message = "Supply the approved immutable release and manifest digest."
  }
}

locals {
  names      = ["www.myexit.com"]
  release_id = var.approved_release == null ? "" : var.approved_release.id
  router     = templatefile("${path.module}/viewer-request.js.tftpl", { release_id = local.release_id })
  config_digest = sha256(jsonencode({
    domains        = local.names, app = null, router = sha256(local.router),
    infrastructure = filesha256("${path.module}/site.tf"),
    certificate    = filesha256("${path.module}/certificate.tf")
  }))
}

resource "aws_acm_certificate_validation" "site" {
  count                   = var.attach_domains ? 1 : 0
  certificate_arn         = aws_acm_certificate.site.arn
  validation_record_fqdns = [for record in aws_acm_certificate.site.domain_validation_options : record.resource_record_name]
}

resource "aws_s3_bucket" "site" {
  bucket = "myexit-marketing-prod-site-881441626827"
  lifecycle { prevent_destroy = true }
}
resource "aws_s3_bucket_public_access_block" "site" {
  bucket                  = aws_s3_bucket.site.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
resource "aws_s3_bucket_versioning" "site" {
  bucket = aws_s3_bucket.site.id
  versioning_configuration { status = "Enabled" }
}
resource "aws_s3_bucket_server_side_encryption_configuration" "site" {
  bucket = aws_s3_bucket.site.id
  rule {
    apply_server_side_encryption_by_default { sse_algorithm = "AES256" }
  }
}
resource "aws_cloudfront_origin_access_control" "site" {
  name                              = "myexit-marketing-prod"
  origin_access_control_origin_type = "s3"
  signing_behavior                  = "always"
  signing_protocol                  = "sigv4"
}
resource "aws_cloudfront_function" "router" {
  name    = "myexit-marketing-prod-routing"
  runtime = "cloudfront-js-2.0"
  comment = "MyExit public marketing host and immutable release selection"
  publish = true
  code    = local.router
  lifecycle {
    precondition {
      condition = var.approved_release == null ? true : (
        var.attach_domains && var.approved_release.config_sha256 == local.config_digest &&
        sha256(data.aws_s3_object.manifest[0].body) == var.approved_release.manifest_sha256
      )
      error_message = "Approval must bind the deployed manifest and production configuration."
    }
  }
}
data "aws_s3_object" "manifest" {
  count  = var.approved_release == null ? 0 : 1
  bucket = aws_s3_bucket.site.id
  key    = "manifests/${local.release_id}.json"
}

resource "aws_cloudfront_response_headers_policy" "site" {
  name = "myexit-marketing-prod-security"
  security_headers_config {
    content_type_options { override = true }
    frame_options {
      frame_option = "DENY"
      override     = true
    }
    referrer_policy {
      referrer_policy = "no-referrer"
      override        = true
    }
    strict_transport_security {
      access_control_max_age_sec = 31536000
      override                   = true
    }
    content_security_policy {
      content_security_policy = "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'"
      override                = true
    }
  }
}
data "aws_cloudfront_cache_policy" "optimized" { name = "Managed-CachingOptimized" }
resource "aws_cloudfront_distribution" "site" {
  enabled         = true
  is_ipv6_enabled = true
  comment         = "MyExit production marketing"
  aliases         = var.attach_domains ? local.names : []
  price_class     = "PriceClass_100"
  origin {
    origin_id                = "marketing-prod-s3"
    domain_name              = aws_s3_bucket.site.bucket_regional_domain_name
    origin_access_control_id = aws_cloudfront_origin_access_control.site.id
  }
  default_cache_behavior {
    target_origin_id           = "marketing-prod-s3"
    viewer_protocol_policy     = "redirect-to-https"
    allowed_methods            = ["GET", "HEAD"]
    cached_methods             = ["GET", "HEAD"]
    compress                   = true
    cache_policy_id            = data.aws_cloudfront_cache_policy.optimized.id
    response_headers_policy_id = aws_cloudfront_response_headers_policy.site.id
    function_association {
      event_type   = "viewer-request"
      function_arn = aws_cloudfront_function.router.arn
    }
  }
  restrictions {
    geo_restriction { restriction_type = "none" }
  }
  viewer_certificate {
    cloudfront_default_certificate = !var.attach_domains
    acm_certificate_arn            = var.attach_domains ? aws_acm_certificate_validation.site[0].certificate_arn : null
    ssl_support_method             = var.attach_domains ? "sni-only" : null
    minimum_protocol_version       = var.attach_domains ? "TLSv1.2_2021" : "TLSv1"
  }
  dynamic "custom_error_response" {
    for_each = [403, 404]
    content {
      error_code            = custom_error_response.value
      response_code         = 404
      response_page_path    = "/errors/404.html"
      error_caching_min_ttl = 0
    }
  }
  depends_on = [aws_s3_bucket_public_access_block.site]
  lifecycle { prevent_destroy = true }
}
resource "aws_s3_bucket_policy" "site" {
  bucket = aws_s3_bucket.site.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid       = "DistributionOnly", Effect = "Allow", Principal = { Service = "cloudfront.amazonaws.com" },
        Action    = "s3:GetObject", Resource = ["${aws_s3_bucket.site.arn}/releases/*", "${aws_s3_bucket.site.arn}/errors/*"],
        Condition = { StringEquals = { "AWS:SourceArn" = aws_cloudfront_distribution.site.arn } }
      },
      {
        Sid       = "TLSOnly", Effect = "Deny", Principal = "*", Action = "s3:*",
        Resource  = [aws_s3_bucket.site.arn, "${aws_s3_bucket.site.arn}/*"],
        Condition = { Bool = { "aws:SecureTransport" = "false" } }
      },
      {
        Sid       = "RequireConditionalWrites", Effect = "Deny", Principal = "*", Action = "s3:PutObject",
        Resource  = ["${aws_s3_bucket.site.arn}/releases/*", "${aws_s3_bucket.site.arn}/manifests/*"],
        Condition = { Null = { "s3:if-none-match" = "true" } }
      }
    ]
  })
}
resource "aws_s3_object" "not_found" {
  bucket        = aws_s3_bucket.site.id
  key           = "errors/404.html"
  content_type  = "text/html; charset=utf-8"
  cache_control = "no-cache"
  content       = "<!doctype html><html lang='en'><meta charset='utf-8'><meta name='robots' content='noindex'><title>Page not found — MyExit</title><h1>Page not found</h1><p><a href='/'>Return to MyExit</a></p></html>"
}
output "distribution_domain" { value = aws_cloudfront_distribution.site.domain_name }
output "distribution_id" { value = aws_cloudfront_distribution.site.id }
output "config_digest" { value = local.config_digest }
