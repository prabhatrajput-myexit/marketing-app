terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "myexit-marketing-tfstate-881441626827"
    key            = "prod/marketing-site.tfstate"
    region         = "us-east-1"
    dynamodb_table = "myexit-marketing-tflock"
    encrypt        = true
    profile        = "myexit-marketing"
  }
}

provider "aws" {
  region              = "us-east-1"
  profile             = "myexit-marketing"
  allowed_account_ids = ["881441626827"]
  default_tags {
    tags = {
      Project     = "myexit-marketing"
      Environment = "prod"
      ManagedBy   = "OpenTofu"
    }
  }
}
