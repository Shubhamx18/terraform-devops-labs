#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! -f "$1" ]]; then
  echo 'Usage: bash plan-review.sh PATH_TO_SAVED_TFPLAN' >&2
  exit 2
fi

command -v terraform >/dev/null 2>&1 || {
  echo 'Terraform CLI is required to decode a saved plan' >&2
  exit 127
}
command -v python3 >/dev/null 2>&1 || {
  echo 'python3 is required to summarize the JSON' >&2
  exit 127
}

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# JSON contains sensitive values; stream only to the parser and never save it.
terraform show -json "$1" | python3 "$script_dir/summarize-plan.py" -
