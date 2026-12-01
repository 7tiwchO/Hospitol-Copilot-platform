#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [[ "${1:-}" == "--down" ]]; then
    docker compose --profile n8n down
elif [[ "${1:-}" == "--n8n" ]]; then
    docker compose --profile n8n up -d --build
else
    docker compose up -d --build
fi
