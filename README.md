# Terraform AWS Beginner Project

My first hands-on Terraform project for learning Infrastructure as Code (IaC) with AWS.

## What I am learning

This project is focused on learning the basics of:

- Terraform
- AWS provider
- Terraform resources
- Terraform variables
- Terraform outputs
- Terraform modules
- Terraform plan and apply
- Basic Git and GitHub workflow

## What this project creates

This project creates two AWS resources:

1. An EC2 instance
2. An S3 bucket

The resources are organized using Terraform modules.

## Project Structure

```text
terraform-aws-beginner/
│
├── README.md
├── .gitignore
├── provider.tf
├── main.tf
├── variables.tf
├── outputs.tf
│
└── modules/
    │
    ├── ec2/
    │   ├── main.tf
    │   ├── variables.tf
    │   └── outputs.tf
    │
    └── s3/
        ├── main.tf
        ├── variables.tf
        └── outputs.tf
```

## How the project works

The root `main.tf` calls two modules:

```text
Root Module
    │
    ├── EC2 Module
    │       └── Creates EC2 instance
    │
    └── S3 Module
            └── Creates S3 bucket
```

### EC2 Module

The EC2 module receives:

- AMI ID
- Instance type
- Instance name

and creates an AWS EC2 instance.

### S3 Module

The S3 module receives:

- Bucket name

and creates an AWS S3 bucket.

## Prerequisites

Before running this project, install:

- Terraform
- AWS CLI
- An AWS account

Configure the AWS CLI:

```bash
aws configure
```

Then verify the configuration:

```bash
aws sts get-caller-identity
```

## Important: Before Running

You must replace the example AMI ID in `main.tf`.

Example:

```hcl
ami_id = "ami-xxxxxxxxxxxxxxxxx"
```

Replace it with an AMI ID that exists in your AWS region.

You must also use a globally unique S3 bucket name:

```hcl
bucket_name = "my-first-terraform-bucket-123456"
```

Change this to your own unique bucket name.

## Terraform Commands

Initialize Terraform:

```bash
terraform init
```

Format the Terraform files:

```bash
terraform fmt
```

Validate the configuration:

```bash
terraform validate
```

See what Terraform will create:

```bash
terraform plan
```

Create the AWS resources:

```bash
terraform apply
```

When Terraform asks for confirmation, enter:

```text
yes
```

View the outputs:

```bash
terraform output
```

## Destroy the Resources

When finished practicing, destroy the resources:

```bash
terraform destroy
```

Enter:

```text
yes
```

This is important because AWS resources can cost money.

## What I Learned

Through this project I am learning how Terraform can be used to define AWS infrastructure as code.

The main concepts practiced are:

- Providers
- Resources
- Variables
- Outputs
- Modules
- `terraform init`
- `terraform fmt`
- `terraform validate`
- `terraform plan`
- `terraform apply`
- `terraform destroy`

## Next Steps

After understanding this project, I plan to learn:

- Terraform variable files
- AWS VPC
- Subnets
- Security Groups
- Internet Gateway
- IAM
- Remote Terraform state
- Terraform state management
- More advanced modules
- AWS infrastructure projects

## Disclaimer

This is a beginner learning project created for practicing Terraform and AWS.

Always review `terraform plan` before applying changes and destroy unused AWS resources to avoid unnecessary costs.