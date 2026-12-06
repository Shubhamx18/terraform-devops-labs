# Terraform variable policy review (offline)

This lab checks Terraform `variable` declarations using a small static source scanner. It does **not** run `terraform apply`, read Terraform state, or access AWS. It is a learning aid, not a full HCL parser.

Run from this lab directory:

```bash
python3 scripts/review_vars.py fixtures/variables.tf
python3 -m unittest discover -s tests -v
```

Flags: `T001` variable missing `description`; `T002` name containing `password`, `secret`, `token` or `key` without `sensitive = true`; `T003` variable with no `type`. Exit code is 1 when findings exist, 0 when clean. Scan review output before using in production: this tool parses simple block examples only and never prints variable values.
