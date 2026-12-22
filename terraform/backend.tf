terraform {
  backend "s3" {
    bucket       = "devops-mastery-challenge-bucket"
    key          = "phase5/terraform.tfstate"
    region       = "ap-south-1"
    encrypt      = true
    use_lockfile = true
  }
}
