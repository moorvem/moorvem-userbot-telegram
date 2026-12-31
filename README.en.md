<div align="center">

<img src="assets/banner.svg" alt="Moorvem Project" width="100%">

<br>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Telethon](https://img.shields.io/badge/Telethon-1.44-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://docs.telethon.dev/)
[![License](https://img.shields.io/badge/License-MIT-f5c542?style=flat-square)](LICENSE)
[![Channel](https://img.shields.io/badge/Telegram-%40moorvemdev-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://t.me/moorvemdev)
[![Stars](https://img.shields.io/github/stars/moorvem/moorvem-userbot-telegram?style=flat-square&color=f5c542)](https://github.com/moorvem/moorvem-userbot-telegram/stargazers)

**[🇮🇩 Indonesia](README.md)** · **🇬🇧 English**

</div>

---

> Modular plugins, inline help through a bot assistant, and a bot
> assistant with its own menu to control the userbot's brain —
> language, prefix, AFK, status, and logo. Written as original code
> for Moorvem Project.

## Features

| | |
| --- | --- |
| 🤖 **Bot assistant** | `/start` in the bot chat shows the logo with buttons: Status · AFK · Language · Prefix · Plugins · Logo. Only the master user is served. |
| 🧩 **83 plugins** | Group admin, antiflood, filters, notes, stickers, download/upload, YouTube, weather, QR code, PDF, converter, premium logo, and more. |
| 📋 **Compact inline help** | `.help` shows just 6 categories — Main, Group, Media, Text, Tools, Owner. Max 12 buttons per page. |
| 🌐 **Language & prefix** | Indonesia / English, command prefix changeable from the bot buttons, stored persistently. |
| 🖼 **Changeable logo** | The default logo is installed automatically as the bot profile photo. Change it from the bot menu or `.setlogo`, reset with `.resetlogo`. |
| ⚡ **Fully automatic** | After deploy, the bot profile — name, description, commands, logo photo — fills itself in. Logs go to the log channel. |

Minimalist premium design: airy text, never dense, `code` styling for
values and commands. Spam/mass features ship as safe/preview versions
to protect your account.

## Deploy

### ⚡ Quick (VPS / local)

```bash
git clone https://github.com/moorvem/moorvem-userbot-telegram.git
cd moorvem-userbot-telegram
cp .env.example .env        # fill it in first, see below
python3 sessiongen.py       # generate SESSION locally
./deploy.sh                 # start + auto-restart + auto profile
```

Requires **Python 3.10+**. Stop: `./stop.sh` ·
Update: `git pull && ./deploy.sh`

### 🟣 Heroku

[![Deploy to Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/moorvem/moorvem-userbot-telegram)

1. Generate your `SESSION` locally first: `python3 sessiongen.py`
   (never generate it through someone else's bot).
2. Click the **Deploy to Heroku** button above, or manually:
   Heroku Dashboard → **New → Create new app** → **Deploy** tab →
   connect this GitHub repo → **Deploy Branch**.
3. Fill in the config vars when prompted (or later under
   **Settings → Config Vars**): `API_ID`, `API_HASH`, `SESSION`,
   `BOT_TOKEN`, `LOG_CHANNEL`, `LANGUAGE`, `PREFIX`.
4. Turn on the worker: **Resources** tab → enable `worker`
   (the `Procfile` already defines it — no web dyno needed).

> [!NOTE]
> Heroku has no free dynos anymore — a paid Eco/Basic plan is
> required. The filesystem is ephemeral: settings, notes, and a
> custom logo reset on restart, so set your defaults through
> `LANGUAGE` / `PREFIX` config vars.

### 🚂 Railway

1. Generate your `SESSION` locally first: `python3 sessiongen.py`.
2. [railway.com](https://railway.com) → **New Project →
   Deploy from GitHub repo** → pick `moorvem-userbot-telegram`.
3. Open the service → **Variables** → add `API_ID`, `API_HASH`,
   `SESSION`, `BOT_TOKEN`, `LOG_CHANNEL`, `LANGUAGE`, `PREFIX`.
4. Deploy. `railway.toml` already sets the start command
   (`python3 bot.py`) and restart-on-failure — nothing else to set.

> [!NOTE]
> Railway usage is billed by resources (trial credit may apply).
> The filesystem is ephemeral: settings, notes, and a custom logo
> reset on redeploy unless you attach a Volume. Set defaults
> through `LANGUAGE` / `PREFIX` variables.

<details>
<summary><b>What you need</b></summary>

<br>

| Item | Where from |
| --- | --- |
| `API_ID` + `API_HASH` | [my.telegram.org](https://my.telegram.org) → API development tools |
| `SESSION` | Generated locally with `sessiongen.py` |
| `BOT_TOKEN` | [@BotFather](https://t.me/BotFather) → new bot, then `/setinline` to enable inline mode |
| `LOG_CHANNEL` | Log channel ID in `-100...` format (optional, bot must be admin there) |

The string session is a **full account key** — never send it to a
chat, a bot, or another person.

</details>

<details>
<summary><b><code>.env</code> contents</b></summary>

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

On Heroku/Railway, set the same keys as config vars / variables
instead of a `.env` file.

</details>

<details>
<summary><b>Deploy with Docker</b></summary>

<br>

```bash
cp .env.example .env   # fill it in first
docker compose up -d --build
```

</details>

## Usage

Default prefix `.` — changeable from the bot menu.

| Command | Function |
| --- | --- |
| `.help` | Inline plugin menu (6 categories) |
| `.help tools` | Plugin details |
| `.ping` | Response check |
| `.status` | Userbot status |
| `.afk reason` | AFK mode |
| `.settings` | Settings (inline) |
| `.moorvem` | Project info |

Or open the bot assistant chat and type `/start` to control
language, prefix, AFK, status, and logo from buttons.

## Plugins

- `plugins/` = Official, `addons/` = your own additions.
- Every plugin exposes `register(registry, default_category)`.
- Example: [`plugins/_example.py`](plugins/_example.py) ·
  Guide: [`plugins/README.md`](plugins/README.md)

> [!WARNING]
> A userbot runs on your personal Telegram account. Use that breaks
> Telegram's rules — spam, member scraping, forced invites,
> auto join/leave — can get the account limited or banned. Use it
> to make your own work easier, not for abuse. Account risk is the
> deployer's.

## License

MIT — Copyright (c) 2026 Moorvem Project ([@moorvemdev](https://t.me/moorvemdev)).
See [LICENSE](LICENSE).

<div align="center">

<sub>Built to help, not to abuse.</sub>

</div>
