# Pre-apply review checklist

## Scope

- [ ] The selected Terraform workspace and backend match the intended environment.
- [ ] The current Git revision and Terraform configuration are known.
- [ ] The plan has no unexpected resource addresses or changes.
- [ ] Any `delete` or `delete + create` operation was explicitly reviewed.
- [ ] Changes to IAM, security groups, network routes, and storage are understood.
- [ ] No secrets, raw state files, or plan artifacts are committed.

## Decision guide

| Plan action | Review question |
|---|---|
| Create | Is this resource needed and correctly scoped? |
| Update | Which settings will change in place? |
| Replace | Why must an existing object be destroyed/recreated? |
| Delete | What service or data depends on this resource? |
| No-op | Does a stable plan match expectations? |
| Read | Will this data source resolve correctly at apply time? |

The summary script reports action categories, not attribute diffs. Review detailed plan changes privately before any apply. A clean `terraform validate` does not establish cloud access or policy compliance.

## Review evidence

Record the environment, plan date, reviewer, potential downtime, data-loss risk, and approval in your normal change-management system. Do not publish unredacted plan output.
