#!/usr/bin/env bash
set -euo pipefail

deployment_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
backup_dir="${deployment_dir}/backups"
timestamp="$(date -u +%Y%m%dT%H%M%SZ)"

cd "${deployment_dir}"
mkdir -p "${backup_dir}"

set -a
source ./.env
set +a

docker compose exec -T postgres pg_dump \
  --username "${POSTGRES_USER}" \
  --dbname "${POSTGRES_DB}" \
  --format custom \
  --no-owner > "${backup_dir}/n8n-${timestamp}.dump"

find "${backup_dir}" -type f -name 'n8n-*.dump' -mtime +14 -delete
echo "Backup complete: ${backup_dir}/n8n-${timestamp}.dump"
