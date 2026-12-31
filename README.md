<div align="center">

# Moorvem Project

**Userbot Telegram modular — ringan, premium, serba otomatis.**

83 plugin • 131 perintah • Bahasa Indonesia / English • Bot assistant inline

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-1.44-blue)](https://docs.telethon.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-moorvem--userbot--telegram-181717)](https://github.com/moorvem/moorvem-userbot-telegram)
[![Channel](https://img.shields.io/badge/Telegram-%40moorvemdev-2CA5E0)](https://t.me/moorvemdev)

</div>

> Dibuat dari 0 dengan referensi pola [Ultroid](https://github.com/TeamUltroid/Ultroid):
> plugin modular, help inline lewat bot assistant, dan bot assistant dengan
> menu sendiri untuk mengatur otak userbot. Kode ditulis ulang original
> untuk Moorvem Project — bukan salinan kode Ultroid.

## Fitur

- **Bot assistant menu sendiri** — `/start` di chat bot tampil dengan logo:
  Status, AFK, Bahasa, Prefix, Plugin, Logo. Hanya master user dilayani.
- **Help inline ringkas** — `.help` menampilkan 6 kategori saja:
  Utama, Grup, Media, Teks, Alat, Owner. Maksimal 12 tombol per halaman.
- **83 plugin** hasil buat ulang dari referensi Ultroid: admin grup,
  antiflood, filter, notes, sticker, download/upload, YouTube, cuaca,
  QR code, PDF, converter, logo premium, dan lainnya.
- **Bahasa & prefix** — Indonesia/English, prefix perintah bisa diganti
  dari tombol bot, tersimpan persisten.
- **Logo bisa diganti** — logo bawaan Moorvem terpasang otomatis jadi
  foto profil bot; user bisa ganti dari menu bot Logo atau `.setlogo`,
  `.resetlogo` kembali ke bawaan.
- **Serba otomatis** — setelah deploy, profil bot (nama, deskripsi,
  perintah, foto logo) terisi sendiri. Log start/AFK/pengaturan masuk
  log channel.
- **Desain minimalis premium** — teks renggang, tidak padat, efek
  `code` untuk nilai dan perintah.
- Fitur spam/massal (broadcast massal, tagall, delayspam, gban) dibuat
  versi aman/preview demi keamanan akun.

## Deploy

### 1. Siapkan bahan

| Bahan | Dari mana |
| --- | --- |
| `API_ID` + `API_HASH` | [my.telegram.org](https://my.telegram.org) → API development tools |
| `SESSION` | Dibuat lokal dengan `sessiongen.py` (langkah 3) |
| `BOT_TOKEN` | [@BotFather](https://t.me/BotFather) → bot baru, lalu `/setinline` untuk mengaktifkan inline mode |
| `LOG_CHANNEL` | ID channel log format `-100...` (opsional, bot harus admin di channel) |

### 2. Clone & install

```bash
git clone https://github.com/moorvem/moorvem-userbot-telegram.git
cd moorvem-userbot-telegram
python3 -m pip install -r requirements.txt
```

Butuh Python 3.10+.

### 3. Buat session

```bash
python3 sessiongen.py
```

Login dengan nomor Telegram sendiri. String session yang keluar adalah
**kunci akun penuh** — jangan kirim ke chat, bot, atau orang lain.

### 4. Isi `.env`

```bash
cp .env.example .env
```

```env
API_ID=
API_HASH=
SESSION=
BOT_TOKEN=
LOG_CHANNEL=
LANGUAGE=id
PREFIX=.
OWNER_NAME=
OWNER_USERNAME=
LOGO_PATH=
AUTO_PROFILE=1
```

### 5. Nyalakan — satu perintah

```bash
./deploy.sh
```

`deploy.sh` memasang dependensi, menyalakan userbot dengan auto-restart
bila crash, memasang auto-start saat reboot (cron, bila tersedia), dan
profil + logo bot terisi otomatis saat start.

Berhenti: `./stop.sh` • Update: `git pull && ./deploy.sh`

### Deploy dengan Docker

```bash
cp .env.example .env   # isi dulu
docker compose up -d --build
```

## Pemakaian

Prefix bawaan `.` (bisa diganti dari menu bot).

```text
.help          menu plugin inline (6 kategori)
.help tools    detail plugin
.ping          cek respon
.status        status userbot
.afk alasan    mode AFK
.settings      pengaturan (inline)
.moorvem       info project
```

Atau buka chat bot assistant dan ketik `/start` untuk mengatur bahasa,
prefix, AFK, status, dan logo dari tombol.

## Plugin

- `plugins/` = Official, `addons/` = tambahan sendiri.
- Setiap plugin punya `register(registry, default_category)`.
- Contoh: [`plugins/_example.py`](plugins/_example.py), panduan:
  [`plugins/README.md`](plugins/README.md).

## Copyright & profil

- © **Moorvem Project • @moorvemdev** — tampil halus di menu inti saja
  (help utama, menu bot, info project) dan wajib dipertahankan sesuai
  [LICENSE](LICENSE).
- Profil akun Telegram dan bot assistant adalah **milik master user**
  (deployer): nama, bio, foto, dan logo hanya diubah atas perintah
  master. Deployer lain memakai session, bot, dan profilnya sendiri.

## Peringatan

Userbot berjalan di akun Telegram pribadi. Pemakaian yang melanggar
aturan Telegram (spam, scrape member, invite paksa, auto join/leave)
bisa membuat akun dibatasi atau diban. Gunakan untuk memudahkan
pekerjaan sendiri, bukan untuk abuse. Risiko akun ditanggung deployer.

## Lisensi

MIT — Copyright (c) 2026 Moorvem Project (@moorvemdev).
Lihat [LICENSE](LICENSE).
