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
    key            = "dev/marketing-site.tfstate"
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
      Environment = "dev"
      ManagedBy   = "OpenTofu"
    }
  }
}

provider "aws" {
  alias               = "dns"
  region              = "us-east-1"
  profile             = "myexit-dev"
  allowed_account_ids = ["502124044057"]
}
