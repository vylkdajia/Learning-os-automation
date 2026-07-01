#!/usr/bin/env bash
set -euo pipefail

python -m aios init
python -m aios note "git co ban"
python -m aios project "document reader web"
python -m aios status
