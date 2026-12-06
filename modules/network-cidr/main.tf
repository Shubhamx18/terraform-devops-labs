locals {
  public_cidr  = cidrsubnet(var.vpc_cidr, var.subnet_newbits, 5)
  private_cidr = cidrsubnet(var.vpc_cidr, var.subnet_newbits, 10)
}
