variable "vpc_cidr" {
  description = "Parent IPv4 CIDR"
  type        = string
  default     = "172.20.0.0/16"
  validation {
    condition     = can(cidrhost(var.vpc_cidr, 0))
    error_message = "vpc_cidr must be a valid CIDR block."
  }
}
variable "subnet_newbits" {
  description = "Additional prefix bits for child subnets"
  type        = number
  default     = 8
  validation {
    condition     = var.subnet_newbits >= 1 && var.subnet_newbits <= 12 && floor(var.subnet_newbits) == var.subnet_newbits
    error_message = "subnet_newbits must be an integer between 1 and 12."
  }
}
