#!/usr/bin/env bash
set -euo pipefail
repo_dir=$(cd "$(dirname "$0")/.." && pwd)
cd "$repo_dir"
cms_env=${MYEXIT_CMS_ENV:-wordpress/.env.local}
if [[ ! -f "$cms_env" ]]; then
  echo "Create the private CMS environment first (see docs/operations.md and wordpress/.env.example)." >&2
  exit 1
fi
exec docker compose --env-file "$cms_env" -f wordpress/compose.yml "$@"
