# How to use findings

- `T001`: Add meaningful descriptions, not placeholders.
- `T002`: Mark secret-like Terraform variables `sensitive = true`; this redacts some CLI output but **does not encrypt Terraform state**. Do not place credentials in `.tfvars` committed to Git.
- `T003`: Give inputs explicit types to catch incorrect values.

This scanner recognizes simple multiline declarations only; it does not parse nested HCL, comments comprehensively, modules, or dynamic expressions. Validate using `terraform fmt -check` and `terraform validate` in an isolated project before merging production changes.
