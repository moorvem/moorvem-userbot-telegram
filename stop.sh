#!/usr/bin/env bash
# Copyright (c) 2026 Moorvem Project (@moorvemdev)
# Stop Moorvem Project (supervisor auto-restart + proses userbot).
set -uo pipefail
cd "$(dirname "$0")"
stopped=0
for f in moorvem.pid moorvem-child.pid; do
  if [ -f "$f" ] && kill -0 "$(cat "$f")" 2>/dev/null; then
    kill "$(cat "$f")" 2>/dev/null || true
    stopped=1
  fi
  rm -f "$f"
done
[ "$stopped" = 1 ] && echo "Moorvem Project berhenti" \
  || echo "Moorvem Project tidak jalan"
