# Terraform Infrastructure Validation

## Pre-deployment Checks

Run these commands inside the selected Terraform module:

terraform fmt -check -recursive
terraform init
terraform validate
terraform plan -out=tfplan
terraform show tfplan

## Deployment

Review the saved plan before applying:

terraform apply tfplan

## Security Checklist

- Never commit AWS access keys.
- Never commit sensitive Terraform state files.
- Keep saved plan files out of version control.
- Use encrypted remote state with restricted access.
- Review IAM permissions and security groups.
- Review resource deletion and replacement before applying.
- Commit the provider dependency lock file.
