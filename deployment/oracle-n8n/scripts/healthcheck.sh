#!/usr/bin/env bash
set -euo pipefail

deployment_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${deployment_dir}"

set -a
source ./.env
set +a

curl --fail --silent --show-error --max-time 15 "https://${N8N_DOMAIN}/healthz"
echo
docker compose ps
