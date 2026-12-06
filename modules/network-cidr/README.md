# Reusable CIDR calculation module

This module demonstrates variables, locals, outputs and CIDR calculations without making cloud API calls.

It uses the learning lab network `172.20.0.0/16` with calculated public `172.20.5.0/24` and private `172.20.10.0/24` subnet blocks.

```bash
cd examples/network-plan
terraform init -backend=false
terraform fmt -check -recursive
terraform validate
terraform plan
```

The module deliberately creates no AWS resources. Treat its output as a planning aid, not an automatic network deployment.
