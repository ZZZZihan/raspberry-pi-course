#!/usr/bin/env bash
set -u

cd "$(dirname "$0")"

LOG_FILE="${HOME}/light-led-experiment.log"

exec /usr/bin/python3 main.py \
  --sensor light \
  --sensor-pin 4 \
  --mode qt \
  --fullscreen \
  --hold 0.05 \
  --poll 0.02 \
  >>"${LOG_FILE}" 2>&1
