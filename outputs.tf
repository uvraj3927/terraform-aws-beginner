output "ec2_instance_id" {
  description = "EC2 instance ID"
  value       = module.ec2_instance.instance_id
}

output "ec2_public_ip" {
  description = "EC2 public IP address"
  value       = module.ec2_instance.public_ip
}

output "s3_bucket_name" {
  description = "S3 bucket name"
  value       = module.s3_bucket.bucket_name
}
