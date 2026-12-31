#!/usr/bin/env bash
# Copyright (c) 2026 Moorvem Project (@moorvemdev)
# Start Moorvem Project di background + auto-restart bila crash.
# Profil dan logo bot terisi otomatis saat userbot start.
set -euo pipefail
cd "$(dirname "$0")"

if [[ "$*" == *selftest* ]]; then
  exec python3 bot.py "$@"
fi

if [ -f moorvem.pid ] && kill -0 "$(cat moorvem.pid)" 2>/dev/null; then
  echo "Moorvem Project sudah jalan (PID $(cat moorvem.pid))"
  exit 0
fi

nohup bash -c '
  while true; do
    python3 bot.py &
    echo $! > moorvem-child.pid
    wait $! || true
    echo "Moorvem Project berhenti, restart otomatis 5 detik…"
    sleep 5
  done
' >> moorvem.log 2>&1 &
echo $! > moorvem.pid
echo "Moorvem Project start otomatis (PID $!)"
