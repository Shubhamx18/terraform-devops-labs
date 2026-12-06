# Terraform plan-review lab

This self-contained lab practices reviewing infrastructure changes **without applying them**. It extends the repository's infrastructure-validation notes and does not alter existing AWS modules.

## Workflow

Generate a plan only in a Terraform working directory that you own:

```bash
terraform init
terraform validate
terraform plan -out=tfplan
```

Inspect a saved plan (from the same environment, with the relevant providers available):

```bash
bash examples/plan-review/scripts/plan-review.sh path/to/tfplan
```

Try the included synthetic fixture without Terraform:

```bash
python3 examples/plan-review/scripts/summarize-plan.py examples/plan-review/fixtures/sample-plan.json
python3 -m unittest discover -s examples/plan-review/tests -v
```

The summary prints only resource addresses and action types; it **never prints resource attribute values**, which may contain credentials. Terraform plan files and their JSON representations may still contain secrets. Keep them out of Git and shared logs.

This review does not guarantee an apply will succeed; infrastructure can change between planning and applying. See `review-checklist.md`.
