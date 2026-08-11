module "ec2_instance" {
  source = "./modules/ec2"

  instance_name = "my-first-terraform-ec2"

  # CHANGE THIS AMI ID according to your AWS region
  ami_id = "ami-0bdc7d025135d7b49"

  instance_type = "t3.micro"
}


module "s3_bucket" {
  source      = "./modules/s3"
  bucket_name = "mybucky414using-tf"
}
