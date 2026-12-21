# DNS stays under owner control. Validation records are obtained from ACM.
resource "aws_acm_certificate" "site" {
  domain_name               = "myexit.com"
  subject_alternative_names = ["www.myexit.com"]
  validation_method         = "DNS"

  lifecycle {
    create_before_destroy = true
  }
}

output "godaddy_validation" {
  value = { for record in aws_acm_certificate.site.domain_validation_options :
    record.domain_name => {
      type  = record.resource_record_type
      name  = trimsuffix(record.resource_record_name, ".myexit.com.")
      value = trimsuffix(record.resource_record_value, ".")
    }
  }
}
