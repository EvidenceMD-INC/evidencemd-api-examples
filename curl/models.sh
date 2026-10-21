#!/usr/bin/env bash
# List the available EvidenceMD models.
set -euo pipefail

curl -sS https://evidencemd.ai/api/v1/models
echo
