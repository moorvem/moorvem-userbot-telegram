#!/usr/bin/env bash
# Copyright (c) 2026 Moorvem Project (@moorvemdev)
# Deploy serba otomatis: install dependensi, siapkan .env bila belum
# ada, nyalakan userbot (auto-restart), dan pasang auto-start saat
# reboot bila cron tersedia. Profil + logo bot terisi otomatis
# oleh userbot saat start (AUTO_PROFILE=1).
set -euo pipefail
cd "$(dirname "$0")"

if python3 -c "import telethon, PIL, qrcode, PyPDF2, yt_dlp, cv2" 2>/dev/null; then
  echo "Dependensi sudah lengkap, lewati install."
else
  python3 -m pip --version >/dev/null 2>&1 \
    || python3 -m ensurepip --upgrade >/dev/null 2>&1 || true
  python3 -m pip install -q -r requirements.txt \
    || pip3 install -q -r requirements.txt
fi

[ -f .env ] || cp .env.example .env
chmod 600 .env

missing=0
for k in API_ID API_HASH SESSION; do
  grep -q "^$k=." .env || { echo "$k belum diisi di .env"; missing=1; }
done
if [ "$missing" = 1 ]; then
  echo "Isi .env dulu, lalu jalankan ./deploy.sh lagi."
  exit 1
fi

# Auto-start saat reboot (best effort, server tanpa cron dilewati)
if command -v crontab >/dev/null 2>&1; then
  (crontab -l 2>/dev/null | grep -v "moorvem-userbot/start.sh" || true
   echo "@reboot cd $PWD && ./start.sh >> moorvem.log 2>&1 # moorvem-userbot/start.sh"
  ) | crontab - 2>/dev/null || true
fi

./stop.sh >/dev/null 2>&1 || true
sleep 1
./start.sh
sleep 3
tail -n 15 moorvem.log 2>/dev/null || true
echo "Moorvem Project terdeploy dan nyala otomatis."
