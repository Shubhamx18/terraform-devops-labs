terraform {
  required_version = ">= 1.3"
}
module "network" {
  source = "../../modules/network-cidr"
}
output "subnet_plan" {
  value = {
    public  = module.network.public_subnet_cidr
    private = module.network.private_subnet_cidr
  }
}
