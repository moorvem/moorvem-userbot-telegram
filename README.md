<div align="center">

<img src="assets/banner.svg" alt="Moorvem Project" width="100%">

<br>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-1.44-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://docs.telethon.dev/)
[![License](https://img.shields.io/badge/License-MIT-f5c542?style=flat-square)](LICENSE)
[![Channel](https://img.shields.io/badge/Telegram-%40moorvemdev-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://t.me/moorvemdev)
[![Stars](https://img.shields.io/github/stars/moorvem/moorvem-userbot-telegram?style=flat-square&color=f5c542)](https://github.com/moorvem/moorvem-userbot-telegram/stargazers)

**🇮🇩 Indonesia** · **[🇬🇧 English](README.en.md)**

</div>

---

> Plugin modular, help inline lewat bot assistant, dan bot assistant
> dengan menu sendiri untuk mengatur otak userbot — bahasa, prefix,
> AFK, status, dan logo. Kode ditulis original untuk Moorvem Project.

## Fitur

| | |
| --- | --- |
| 🤖 **Bot assistant** | `/start` di chat bot tampil dengan logo: Status · AFK · Bahasa · Prefix · Plugin · Logo. Hanya master user dilayani. |
| 🧩 **83 plugin** | Admin grup, antiflood, filter, notes, sticker, download/upload, YouTube, cuaca, QR code, PDF, converter, logo premium, dan lainnya. |
| 📋 **Help inline ringkas** | `.help` menampilkan 6 kategori saja — Utama, Grup, Media, Teks, Alat, Owner. Maksimal 12 tombol per halaman. |
| 🌐 **Bahasa & prefix** | Indonesia / English, prefix perintah bisa diganti dari tombol bot, tersimpan persisten. |
| 🖼 **Logo bisa diganti** | Logo bawaan terpasang otomatis jadi foto profil bot. Ganti dari menu bot atau `.setlogo`, kembali dengan `.resetlogo`. |
| ⚡ **Serba otomatis** | Setelah deploy, profil bot — nama, deskripsi, perintah, foto logo — terisi sendiri. Log masuk log channel. |

Desain minimalis premium: teks renggang, tidak padat, efek `code`
untuk nilai dan perintah. Fitur spam/massal dibuat versi aman/preview
demi keamanan akun.

## Deploy

### ⚡ Cepat (VPS / lokal)

```bash
git clone https://github.com/moorvem/moorvem-userbot-telegram.git
cd moorvem-userbot-telegram
cp .env.example .env        # isi dulu, lihat di bawah
python3 sessiongen.py       # buat SESSION lokal
./deploy.sh                 # nyala + auto-restart + profil otomatis
```

Butuh **Python 3.10+**. Berhenti: `./stop.sh` ·
Update: `git pull && ./deploy.sh`

### 🟣 Heroku

[![Deploy to Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/moorvem/moorvem-userbot-telegram)

1. Buat `SESSION` dulu secara lokal: `python3 sessiongen.py`
   (jangan pernah buat lewat bot orang lain).
2. Klik tombol **Deploy to Heroku** di atas, atau manual:
   Dashboard Heroku → **New → Create new app** → tab **Deploy** →
   hubungkan repo GitHub ini → **Deploy Branch**.
3. Isi config vars saat diminta (atau belakangan di
   **Settings → Config Vars**): `API_ID`, `API_HASH`, `SESSION`,
   `BOT_TOKEN`, `LOG_CHANNEL`, `LANGUAGE`, `PREFIX`.
4. Nyalakan worker: tab **Resources** → aktifkan `worker`
   (`Procfile` sudah disiapkan — tidak butuh web dyno).

> [!NOTE]
> Heroku sudah tidak punya dyno gratis — perlu plan berbayar
> Eco/Basic. Filesystem-nya sementara: pengaturan, notes, dan logo
> custom ter-reset saat restart, jadi atur bawaan lewat config vars
> `LANGUAGE` / `PREFIX`.

### 🚂 Railway

1. Buat `SESSION` dulu secara lokal: `python3 sessiongen.py`.
2. [railway.com](https://railway.com) → **New Project →
   Deploy from GitHub repo** → pilih `moorvem-userbot-telegram`.
3. Buka service-nya → **Variables** → tambah `API_ID`, `API_HASH`,
   `SESSION`, `BOT_TOKEN`, `LOG_CHANNEL`, `LANGUAGE`, `PREFIX`.
4. Deploy. `railway.toml` sudah mengatur start command
   (`python3 bot.py`) dan restart saat gagal — tidak ada lagi yang
   perlu diatur.

> [!NOTE]
> Railway berbayar sesuai pemakaian resource (kredit trial mungkin
> berlaku). Filesystem-nya sementara: pengaturan, notes, dan logo
> custom ter-reset saat redeploy kecuali pasang Volume. Atur bawaan
> lewat variables `LANGUAGE` / `PREFIX`.

<details>
<summary><b>Bahan yang disiapkan</b></summary>

<br>

| Bahan | Dari mana |
| --- | --- |
| `API_ID` + `API_HASH` | [my.telegram.org](https://my.telegram.org) → API development tools |
| `SESSION` | Dibuat lokal dengan `sessiongen.py` |
| `BOT_TOKEN` | [@BotFather](https://t.me/BotFather) → bot baru, lalu `/setinline` untuk mengaktifkan inline mode |
| `LOG_CHANNEL` | ID channel log format `-100...` (opsional, bot harus admin di channel) |

String session adalah **kunci akun penuh** — jangan kirim ke chat,
bot, atau orang lain.

</details>

<details>
<summary><b>Isi <code>.env</code></b></summary>

<br>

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

Di Heroku/Railway, isi kunci yang sama sebagai config vars /
variables, bukan file `.env`.

</details>

<details>
<summary><b>Deploy dengan Docker</b></summary>

<br>

```bash
cp .env.example .env   # isi dulu
docker compose up -d --build
```

</details>

## Pemakaian

Prefix bawaan `.` — bisa diganti dari menu bot.

| Perintah | Fungsi |
| --- | --- |
| `.help` | Menu plugin inline (6 kategori) |
| `.help tools` | Detail plugin |
| `.ping` | Cek respon |
| `.status` | Status userbot |
| `.afk alasan` | Mode AFK |
| `.settings` | Pengaturan (inline) |
| `.moorvem` | Info project |

Atau buka chat bot assistant dan ketik `/start` untuk mengatur
bahasa, prefix, AFK, status, dan logo dari tombol.

## Plugin

- `plugins/` = Official, `addons/` = tambahan sendiri.
- Setiap plugin punya `register(registry, default_category)`.
- Contoh: [`plugins/_example.py`](plugins/_example.py) ·
  Panduan: [`plugins/README.md`](plugins/README.md)

> [!WARNING]
> Userbot berjalan di akun Telegram pribadi. Pemakaian yang
> melanggar aturan Telegram — spam, scrape member, invite paksa,
> auto join/leave — bisa membuat akun dibatasi atau diban. Gunakan
> untuk memudahkan pekerjaan sendiri, bukan untuk abuse. Risiko akun
> ditanggung deployer.

## Lisensi

MIT — Copyright (c) 2026 Moorvem Project ([@moorvemdev](https://t.me/moorvemdev)).
Lihat [LICENSE](LICENSE).

<div align="center">

<sub>Dibuat untuk memudahkan, bukan untuk abuse.</sub>

</div>
