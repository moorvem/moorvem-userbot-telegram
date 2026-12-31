# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Inti Moorvem Project userbot + bot assistant.

Dibuat dari 0. Referensi pola: Ultroid (help inline kategori, bot assistant
menu sendiri, plugin Official/Addons/Inline/Owner). Bukan salinan kode Ultroid.

Sistem deploy: siapa pun yang men-deploy, copyright Moorvem Project
(@moorvemdev) tetap. Profil akun dan bot adalah milik master user
(deployer) — nama/bio/foto profil hanya diubah atas perintah master.
"""
import asyncio
import hashlib
import json
import os
import time
import urllib.request
from pathlib import Path

from telethon import Button, TelegramClient, events
from telethon.sessions import StringSession

from . import COPYRIGHT_LINE, PROJECT, __version__
from .config import ROOT, Config
from .helpers import esc, human_duration, tree
from .i18n import t
from .registry import GROUPS, Registry, plugin_group
from .state import JsonStore, Settings

TMP = ROOT / "data" / "tmp"


class Context:
    """Konteks satu perintah userbot untuk handler plugin."""

    def __init__(self, app, event, command, argstr):
        self.app = app
        self.event = event
        self.client = app.client
        self.command = command
        self.args = argstr.split() if argstr else []
        self.argstr = argstr.strip()
        self.lang = app.settings.language
        self.prefix = app.settings.prefix
        self.store = app.store

    def t(self, key):
        return t(self.lang, key)

    def say(self, id_text, en_text):
        return en_text if self.lang == "en" else id_text

    async def edit(self, text, **kwargs):
        try:
            return await self.event.edit(text, parse_mode="html", link_preview=False, **kwargs)
        except Exception:
            return await self.event.respond(text, parse_mode="html", link_preview=False, **kwargs)

    async def tree(self, title, lines=(), footer=None, style="clean"):
        return await self.edit(tree(title, lines, footer, style))

    async def error(self, message):
        return await self.tree(self.t("error"), [esc(message)])

    async def reply_msg(self):
        return await self.event.get_reply_message()

    async def reply_user(self):
        msg = await self.reply_msg()
        if msg and msg.sender_id:
            try:
                return await self.client.get_entity(msg.sender_id)
            except Exception:
                return None
        return None

    async def download_reply(self):
        msg = await self.reply_msg()
        if not msg or not msg.media:
            return None, None
        TMP.mkdir(parents=True, exist_ok=True)
        path = await msg.download_media(file=str(TMP) + "/")
        return msg, Path(path) if path else None

    async def send_file(self, path, caption=""):
        return await self.client.send_file(
            self.event.chat_id, str(path), caption=caption,
            parse_mode="html", reply_to=self.event.id)


class MoorvemApp:
    def __init__(self):
        self.config = Config.load()
        self.settings = Settings(self.config.language, self.config.prefix)
        self.store = JsonStore("store")
        self.afk_store = JsonStore("afk")
        self.registry = Registry().load_all()
        self.started = time.time()
        self.client = TelegramClient(
            StringSession(self.config.session), self.config.api_id, self.config.api_hash)
        self.client.parse_mode = "html"
        self.bot = None
        if self.config.bot_token:
            self.bot = TelegramClient(
                StringSession(), self.config.api_id, self.config.api_hash)
            self.bot.parse_mode = "html"
        self.me = None
        self.bot_me = None
        self.afk_cooldown = {}
        self.tasks = {}
        self.log_lines = []
        self.awaiting_logo = False

    # ---------- util ----------
    @property
    def lang(self):
        return self.settings.language

    def t(self, key):
        return t(self.lang, key)

    def say(self, id_text, en_text):
        return en_text if self.lang == "en" else id_text

    def owner_label(self):
        if self.config.owner_name:
            return self.config.owner_name
        if self.me:
            name = " ".join(x for x in [self.me.first_name, self.me.last_name] if x)
            return name or (f"@{self.me.username}" if self.me.username else str(self.me.id))
        return "-"

    def uptime(self):
        return human_duration(time.time() - self.started)

    def afk(self):
        return self.afk_store.data

    def set_afk(self, active, reason=""):
        self.afk_store.data = {
            "active": bool(active), "reason": reason,
            "since": time.time() if active else self.afk_store.get("since", 0),
        }
        self.afk_store.save()

    async def log(self, title, lines=()):
        text = tree(title, list(lines))
        self.log_lines.append(text)
        self.log_lines = self.log_lines[-50:]
        print(text.replace("<b>", "").replace("</b>", ""), flush=True)
        if not self.config.log_channel:
            return
        try:
            channel = int(self.config.log_channel)
        except ValueError:
            return
        for client in (self.bot, self.client):
            if client is None:
                continue
            try:
                await client.send_message(channel, text, parse_mode="html", link_preview=False)
                return
            except Exception:
                continue

    def status_lines(self):
        afk = self.afk()
        account = esc(self.owner_label())
        if self.me and self.me.username:
            account += f" <code>@{esc(self.me.username)}</code>"
        return [
            f"{PROJECT} <code>v{__version__}</code>",
            f"{self.t('account')}  {account}",
            f"{self.t('uptime')}  <code>{self.uptime()}</code>  •  AFK <code>{'ON' if afk.get('active') else 'OFF'}</code>",
            f"{self.t('language')}  <code>{'English' if self.lang == 'en' else 'Indonesia'}</code>"
            f"  •  {self.t('prefix')}  <code>{esc(self.settings.prefix)}</code>",
            f"{self.t('plugins')}  <code>{len(self.registry.plugins)}</code>"
            f"  •  {self.t('commands')}  <code>{len(set(id(c) for c in self.registry.commands.values()))}</code>",
            f"{self.t('inline_bot')}  <code>@{self.bot_me.username}</code>" if self.bot_me else f"{self.t('inline_bot')}  <code>-</code>",
        ]

    # ---------- inline help / pengaturan ----------
    def group_label(self, key):
        for k, label_id, label_en, emoji, _names in GROUPS:
            if k == key:
                return emoji, (label_en if self.lang == "en" else label_id)
        return "🧩", key

    def help_text(self):
        # Menu inti: copyright halus cukup di sini + menu bot.
        return tree(self.t("help_title"), [
            self.t('help_pick'),
            f"<code>{len(self.registry.plugins)}</code> {self.t('plugins').lower()}  •  "
            f"<code>{esc(self.settings.prefix)}help &lt;plugin&gt;</code>",
        ], COPYRIGHT_LINE, style="tree")

    def help_buttons(self):
        rows, groups = [], [g for g in GROUPS if self.registry.by_group(g[0])]
        for i in range(0, len(groups), 2):
            row = []
            for key, _id, _en, _e, _n in groups[i:i + 2]:
                emoji, label = self.group_label(key)
                row.append(Button.inline(
                    f"{emoji} {label} ({len(self.registry.by_group(key))})",
                    data=f"mp:cat:{key}".encode()))
            rows.append(row)
        if self.bot_me:
            rows.append([Button.url(f"🤖 {self.say('Menu Bot', 'Bot Menu')}",
                                    f"https://t.me/{self.bot_me.username}?start=menu")])
        rows.append([Button.inline(f"✖ {self.t('close')}", data=b"mp:close")])
        return rows

    PAGE = 12  # tombol plugin per halaman, biar tidak panjang

    def category_page(self, category, page=0):
        plugins = self.registry.by_group(category)
        pages = max(1, (len(plugins) + self.PAGE - 1) // self.PAGE)
        return plugins, min(max(page, 0), pages - 1), pages

    def category_text(self, category, page=0):
        plugins, page, pages = self.category_page(category, page)
        emoji, label = self.group_label(category)
        line = f"{self.say('Pilih plugin', 'Pick a plugin')}  •  <code>{len(plugins)}</code>"
        if pages > 1:
            line += f"  •  <code>{page + 1}/{pages}</code>"
        return tree(label, [line])

    def category_buttons(self, category, page=0):
        plugins, page, pages = self.category_page(category, page)
        names = [p.name for p in plugins[page * self.PAGE:(page + 1) * self.PAGE]]
        rows = []
        for i in range(0, len(names), 3):
            rows.append([Button.inline(n[:24], data=f"mp:plug:{n}".encode())
                         for n in names[i:i + 3]])
        nav = [Button.inline(f"⬅ {self.t('back')}", data=b"mp:help")]
        if pages > 1:
            if page > 0:
                nav.append(Button.inline("◀", data=f"mp:cat:{category}:{page - 1}".encode()))
            if page < pages - 1:
                nav.append(Button.inline("▶", data=f"mp:cat:{category}:{page + 1}".encode()))
        nav.append(Button.inline(f"✖ {self.t('close')}", data=b"mp:close"))
        rows.append(nav)
        return rows

    def plugin_text(self, name):
        info = self.registry.plugins.get(name)
        if not info:
            return tree(self.t("not_found"), [f"<code>{esc(name)}</code>"])
        p = self.settings.prefix
        lines = [f"<i>{esc(info.desc(self.lang))}</i>", ""]
        for cmd in info.commands:
            lines.append(f"<code>{esc(p + cmd.usage)}</code> — {esc(cmd.desc(self.lang))}")
        return tree(info.name, lines)

    def settings_text(self):
        return tree(self.t('settings'), [
            f"{self.t('language')}  <code>{'English' if self.lang == 'en' else 'Indonesia'}</code>",
            f"{self.t('prefix')}  <code>{esc(self.settings.prefix)}</code>",
            f"{self.t('logo')}  <code>{esc(self.logo_label())}</code>",
            f"{self.t('master_profile')}  {esc(self.owner_label())}",
        ])

    def settings_buttons(self, prefix_cb="mp"):
        return [
            [Button.inline(f"🌐 {self.t('language')}", data=f"{prefix_cb}:lang".encode()),
             Button.inline(f"⌨️ {self.t('prefix')}", data=f"{prefix_cb}:prefix".encode())],
            [Button.inline(f"🖼 {self.t('logo')}", data=f"{prefix_cb}:logo".encode()),
             Button.inline(f"✖ {self.t('close')}", data=f"{prefix_cb}:close".encode())],
        ]

    def logo_text(self):
        return tree(self.t("logo"), [
            f"<code>{esc(self.logo_label())}</code>",
            self.t("logo_hint"),
        ])

    def logo_buttons(self):
        return [
            [Button.inline(f"🖼 {self.t('change_logo')}", data=b"mb:logo_change"),
             Button.inline(f"↩ {self.t('reset_logo')}", data=b"mb:logo_reset")],
            [Button.inline(f"⬅ {self.t('back')}", data=b"mb:menu")],
        ]

    async def send_bot_menu(self, event):
        """Menu bot tampil dengan logo aktif (bawaan/custom user)."""
        logo = self.logo_path()
        if logo.exists():
            return await event.reply(
                self.bot_menu_text(), file=str(logo),
                buttons=self.bot_menu_buttons(), parse_mode="html")
        return await event.reply(self.bot_menu_text(), parse_mode="html",
                                 buttons=self.bot_menu_buttons())

    def lang_buttons(self, prefix_cb="mp"):
        return [
            [Button.inline("🇮🇩 Indonesia", data=f"{prefix_cb}:lang:id".encode()),
             Button.inline("🇬🇧 English", data=f"{prefix_cb}:lang:en".encode())],
            [Button.inline(f"⬅ {self.t('back')}", data=f"{prefix_cb}:settings".encode())],
        ]

    def prefix_buttons(self, prefix_cb="mp"):
        return [
            [Button.inline(p, data=f"{prefix_cb}:prefix:{p}".encode())
             for p in (".", "!", "/", "#")],
            [Button.inline(f"⬅ {self.t('back')}", data=f"{prefix_cb}:settings".encode())],
        ]

    async def send_inline(self, event, query):
        """Kirim menu inline lewat bot assistant (pola Ultroid)."""
        if not self.bot_me:
            return False
        try:
            results = await self.client.inline_query(self.bot_me.username, query)
            if not results:
                return False
            await results[0].click(event.chat_id, hide_via=True,
                                   reply_to=event.reply_to_msg_id)
            await event.delete()
            return True
        except Exception:
            return False

    # ---------- bot assistant: menu sendiri atur otak userbot ----------
    def bot_menu_text(self):
        return tree(PROJECT, [
            self.t('bot_menu'),
            f"{self.t('master_profile')}  {esc(self.owner_label())}",
        ], COPYRIGHT_LINE)

    def bot_menu_buttons(self):
        afk_on = bool(self.afk().get("active"))
        return [
            [Button.inline(f"📊 {self.t('status')}", data=b"mb:status"),
             Button.inline("👋 AFK OFF" if afk_on else "💤 AFK ON", data=b"mb:afk")],
            [Button.inline(f"🌐 {self.t('language')}", data=b"mb:lang"),
             Button.inline(f"⌨️ {self.t('prefix')}", data=b"mb:prefix")],
            [Button.inline(f"🧩 {self.t('plugins')}", data=b"mb:plugins"),
             Button.inline(f"🖼 {self.t('logo')}", data=b"mb:logo")],
            [Button.inline(f"🔄 {self.t('refresh')}", data=b"mb:menu")],
            [Button.inline(f"✖ {self.t('close')}", data=b"mb:close")],
        ]

    async def apply_language(self, language):
        self.settings.set_language(language)
        await self.log(self.t("settings"), [self.t('language_set')])

    async def apply_prefix(self, prefix):
        self.settings.set_prefix(prefix)
        await self.log(self.t("settings"),
                       [f"{self.t('prefix_set')}  <code>{esc(prefix)}</code>"])

    async def toggle_afk(self, reason=""):
        if self.afk().get("active"):
            since = self.afk().get("since", time.time())
            self.set_afk(False)
            await self.log(self.t("afk_off"),
                           [f"⏱ {self.t('duration')}: {human_duration(time.time() - since)}"])
            return False
        self.set_afk(True, reason)
        await self.log(self.t("afk_on"), [f"💬 {esc(reason)}"] if reason else [])
        return True

    def _bot_api(self, method, payload):
        if not self.config.bot_token:
            return
        req = urllib.request.Request(
            f"https://api.telegram.org/bot{self.config.bot_token}/{method}",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=5).read()
        except Exception:
            pass

    # ---------- logo bot (bawaan Moorvem, bisa diganti user) ----------
    def logo_path(self):
        custom = ROOT / "data" / "custom-logo.png"
        if self.settings.logo_custom and custom.exists():
            return custom
        if self.config.logo_path:
            p = Path(self.config.logo_path).expanduser()
            if not p.is_absolute():
                p = ROOT / p
            if p.exists():
                return p
        default = ROOT / "assets" / "logo.png"
        if not default.exists():
            # Repo GitHub menyimpan logo sebagai teks base64; decode sekali.
            encoded = ROOT / "assets" / "logo.png.b64"
            if encoded.exists():
                import base64
                default.write_bytes(base64.b64decode(encoded.read_text()))
        return default

    def logo_label(self):
        return self.t("logo_custom" if self.settings.logo_custom
                      else "logo_default")

    async def set_logo(self, source_path):
        """Simpan logo custom user (persegi, maks 1024) + update foto bot."""
        from PIL import Image
        img = Image.open(source_path).convert("RGBA")
        size = 1024
        bg = Image.new("RGBA", (size, size), (255, 255, 255, 255))
        img.thumbnail((size, size), Image.LANCZOS)
        bg.alpha_composite(img, ((size - img.width) // 2,
                                 (size - img.height) // 2))
        out = ROOT / "data" / "custom-logo.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        bg.convert("RGB").save(out, optimize=True)
        self.settings.set_logo_custom(True)
        await self.sync_bot_photo()
        await self.log(self.t("logo"), [self.t("logo_changed")])
        return out

    async def reset_logo(self):
        (ROOT / "data" / "custom-logo.png").unlink(missing_ok=True)
        self.settings.set_logo_custom(False)
        await self.sync_bot_photo()
        await self.log(self.t("logo"), [self.t("logo_reset")])

    async def sync_bot_photo(self):
        """Foto profil bot = logo aktif. Hanya unggah bila berubah."""
        if not self.bot or not self.config.auto_profile:
            return
        path = self.logo_path()
        if not path.exists():
            return
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if (self.settings.store.get("bot_logo_hash") == digest
                and self.bot_me and getattr(self.bot_me, "photo", None)):
            return
        try:
            from telethon.tl.functions.photos import UploadProfilePhotoRequest
            uploaded = await self.bot.upload_file(str(path))
            await self.bot(UploadProfilePhotoRequest(file=uploaded))
            self.settings.store.set("bot_logo_hash", digest)
            self.bot_me = await self.bot.get_me()
            print(f"logo bot terpasang: {path.name} ({self.logo_label()})",
                  flush=True)
        except Exception as exc:
            print(f"logo bot gagal dipasang: {exc}", flush=True)

    async def sync_bot_profile(self):
        """Serba otomatis setelah deploy/start: nama, deskripsi,
        perintah, dan foto logo bot terisi sendiri. Profil akun
        master user tidak disentuh."""
        if not self.config.auto_profile:
            return
        desc = f"{self.t('bot_desc')} • {self.owner_label()}"
        loop = asyncio.get_running_loop()
        name = (f"{self.config.owner_name} • {PROJECT}"
                if self.config.owner_name else PROJECT)
        await loop.run_in_executor(None, self._bot_api, "setMyName",
                                   {"name": name[:64]})
        await loop.run_in_executor(None, self._bot_api, "setMyDescription",
                                   {"description": desc[:512]})
        await loop.run_in_executor(None, self._bot_api, "setMyShortDescription",
                                   {"short_description": f"{PROJECT} • @moorvemdev"[:120]})
        commands = [
            {"command": c, "description": d} for c, d in [
                ("start", self.t("menu")), ("status", self.t("status")),
                ("logo", self.t("logo")), ("lang", self.t("language")),
                ("prefix", self.t("prefix")), ("afk", "AFK"),
                ("unafk", "AFK OFF"), ("ping", "Ping"),
            ]]
        await loop.run_in_executor(None, self._bot_api, "setMyCommands",
                                   {"commands": commands})
        await self.sync_bot_photo()

    # ---------- handler ----------
    def register_handlers(self):
        app = self

        @self.client.on(events.NewMessage(outgoing=True))
        async def on_owner(event):
            text = event.raw_text or ""
            prefix = app.settings.prefix
            if text.startswith(prefix) and len(text) > len(prefix):
                body = text[len(prefix):].strip()
                if not body:
                    return
                name, _, argstr = body.partition(" ")
                cmd = app.registry.commands.get(name.lower())
                if cmd:
                    ctx = Context(app, event, cmd, argstr)
                    try:
                        await cmd.handler(ctx)
                    except Exception as exc:
                        await ctx.error(str(exc)[:300])
                    return
            # Pesan biasa pemilik = kembali, AFK mati (kecuali chat ke bot sendiri)
            if app.afk().get("active") and not (app.bot_me and event.chat_id == app.bot_me.id):
                await app.toggle_afk()

        @self.client.on(events.NewMessage(incoming=True))
        async def on_incoming(event):
            if event.sender_id == (app.me.id if app.me else None):
                return
            for _name, watcher in app.registry.watchers:
                try:
                    await watcher(app, event)
                except Exception:
                    pass
            afk = app.afk()
            if not afk.get("active"):
                return
            mentioned = bool(getattr(event.message, "mentioned", False))
            if not (event.is_private or mentioned):
                return
            if app.bot_me and event.sender_id == app.bot_me.id:
                return
            key = event.sender_id
            if time.time() - app.afk_cooldown.get(key, 0) < 300:
                return
            app.afk_cooldown[key] = time.time()
            lines = [f"💤 {app.t('afk_reply')}"]
            if afk.get("reason"):
                lines.append(f"💬 {app.t('reason')}: {esc(afk['reason'])}")
            if afk.get("since"):
                lines.append(f"⏱ {app.t('since')}: "
                             f"{human_duration(time.time() - afk['since'])}")
            try:
                await event.reply(tree(PROJECT, lines),
                                  parse_mode="html", link_preview=False)
            except Exception:
                pass

        if not self.bot:
            return

        @self.bot.on(events.InlineQuery)
        async def on_inline(event):
            if app.me and event.sender_id != app.me.id:
                await event.answer([])
                return
            query = (event.text or "").strip().lower()
            if query in ("", "help"):
                text, buttons = app.help_text(), app.help_buttons()
            elif query == "settings":
                text, buttons = app.settings_text(), app.settings_buttons("mp")
            elif query == "lang":
                text = tree(app.t('choose_language'), [])
                buttons = app.lang_buttons("mp")
            elif query == "prefix":
                text = tree(app.t('choose_prefix'), [])
                buttons = app.prefix_buttons("mp")
            else:
                await event.answer([])
                return
            result = event.builder.article(
                title=PROJECT, description=app.t("help_pick"), text=text,
                parse_mode="html", buttons=buttons, link_preview=False)
            await event.answer([result], cache_time=0)

        @self.bot.on(events.CallbackQuery)
        async def on_callback(event):
            if app.me and event.sender_id != app.me.id:
                await event.answer(app.t("owner_only"), alert=True)
                return
            data = event.data.decode()
            kind, _, rest = data.partition(":")
            action, _, value = rest.partition(":")
            try:
                if action == "close":
                    await event.delete()
                elif action == "help":
                    await event.edit(app.help_text(), buttons=app.help_buttons(),
                                     parse_mode="html", link_preview=False)
                elif action == "cat":
                    group, _, pg = value.partition(":")
                    page = int(pg) if pg.isdigit() else 0
                    await event.edit(app.category_text(group, page),
                                     buttons=app.category_buttons(group, page),
                                     parse_mode="html", link_preview=False)
                elif action == "plug":
                    info = app.registry.plugins.get(value)
                    back = None
                    if info:
                        group = plugin_group(info.name)
                        names = [x.name for x in app.registry.by_group(group)]
                        page = names.index(info.name) // app.PAGE if info.name in names else 0
                        back = [[Button.inline(f"⬅ {app.t('back')}",
                                                data=f"mp:cat:{group}:{page}".encode()),
                                 Button.inline(f"✖ {app.t('close')}", data=b"mp:close")]]
                    await event.edit(app.plugin_text(value), buttons=back,
                                     parse_mode="html", link_preview=False)
                elif action == "settings":
                    await event.edit(app.settings_text(),
                                     buttons=app.settings_buttons(kind),
                                     parse_mode="html", link_preview=False)
                elif action == "lang" and value in ("id", "en"):
                    await app.apply_language(value)
                    await event.edit(app.settings_text(),
                                     buttons=app.settings_buttons(kind),
                                     parse_mode="html", link_preview=False)
                elif action == "lang":
                    await event.edit(tree(app.t('choose_language'), []),
                                     buttons=app.lang_buttons(kind),
                                     parse_mode="html", link_preview=False)
                elif action == "prefix" and value:
                    await app.apply_prefix(value)
                    await event.edit(app.settings_text(),
                                     buttons=app.settings_buttons(kind),
                                     parse_mode="html", link_preview=False)
                elif action == "prefix":
                    await event.edit(tree(app.t('choose_prefix'), []),
                                     buttons=app.prefix_buttons(kind),
                                     parse_mode="html", link_preview=False)
                elif action == "logo" and kind == "mb":
                    await event.edit(app.logo_text(),
                                     buttons=app.logo_buttons(),
                                     parse_mode="html", link_preview=False)
                elif action == "logo":
                    await event.edit(app.logo_text(),
                                     buttons=[[Button.inline(
                                         f"⬅ {app.t('back')}",
                                         data=f"{kind}:settings".encode())]],
                                     parse_mode="html", link_preview=False)
                elif kind == "mb" and action == "logo_change":
                    app.awaiting_logo = True
                    await event.edit(tree(app.t("logo"),
                                          [app.t("logo_send")]),
                                     buttons=[[Button.inline(
                                         f"⬅ {app.t('back')}", data=b"mb:logo")]],
                                     parse_mode="html", link_preview=False)
                elif kind == "mb" and action == "logo_reset":
                    app.awaiting_logo = False
                    await app.reset_logo()
                    await event.delete()
                    await app.bot.send_message(
                        event.sender_id, app.bot_menu_text(),
                        file=str(app.logo_path()),
                        buttons=app.bot_menu_buttons(), parse_mode="html")
                elif kind == "mb" and action == "menu":
                    await event.edit(app.bot_menu_text(), buttons=app.bot_menu_buttons(),
                                     parse_mode="html", link_preview=False)
                elif kind == "mb" and action == "status":
                    await event.edit(tree(app.t('status'), app.status_lines()),
                                     buttons=[[Button.inline(f"⬅ {app.t('back')}", data=b"mb:menu"),
                                               Button.inline(f"🔄 {app.t('refresh')}", data=b"mb:status")]],
                                     parse_mode="html", link_preview=False)
                elif kind == "mb" and action == "afk":
                    await app.toggle_afk()
                    await event.edit(app.bot_menu_text(), buttons=app.bot_menu_buttons(),
                                     parse_mode="html", link_preview=False)
                elif kind == "mb" and action == "plugins":
                    lines = []
                    for key, _id, _en, _e, _n in GROUPS:
                        count = len(app.registry.by_group(key))
                        if count:
                            emoji, label = app.group_label(key)
                            lines.append(f"{emoji} {esc(label)}  <code>{count}</code>")
                    lines.append(f"<code>{esc(app.settings.prefix)}help</code>")
                    await event.edit(tree(app.t('plugins'), lines),
                                     buttons=[[Button.inline(f"⬅ {app.t('back')}", data=b"mb:menu")]],
                                     parse_mode="html", link_preview=False)
            except Exception:
                pass
            try:
                await event.answer()
            except Exception:
                pass

        @self.bot.on(events.NewMessage(incoming=True))
        async def on_bot_message(event):
            if not event.is_private:
                return
            text = (event.raw_text or "").strip()
            # Whisper: penerima membuka pesan rahasia dengan kode
            if text.lower().startswith("/whisper"):
                code = text.split(maxsplit=1)[1].strip() if " " in text else ""
                whispers = app.store.get("whispers", {})
                item = whispers.get(code)
                sender = await event.get_sender()
                username = (getattr(sender, "username", "") or "").lower()
                if item and username == item.get("to", "").lower().lstrip("@"):
                    await event.reply(tree("Whisper", [esc(item["text"])]), parse_mode="html")
                else:
                    await event.reply(tree(app.t("not_found"), []),
                                      parse_mode="html")
                return
            if app.me and event.sender_id != app.me.id:
                await event.reply(tree(app.t("owner_only"), []),
                                  parse_mode="html")
                return
            low = text.lower()
            if event.photo and (app.awaiting_logo
                                or low.startswith("/setlogo")):
                app.awaiting_logo = False
                TMP.mkdir(parents=True, exist_ok=True)
                path = await event.download_media(file=str(TMP) + "/")
                try:
                    await app.set_logo(path)
                finally:
                    Path(path).unlink(missing_ok=True)
                await event.reply(tree(app.t("logo"),
                                       [app.t("logo_changed")]),
                                  parse_mode="html")
                await app.send_bot_menu(event)
            elif low.startswith("/logo"):
                await event.reply(app.logo_text(), file=str(app.logo_path()),
                                  buttons=app.logo_buttons(),
                                  parse_mode="html")
            elif low.startswith("/resetlogo"):
                await app.reset_logo()
                await app.send_bot_menu(event)
            elif low.startswith("/status"):
                await event.reply(tree(app.t('status'), app.status_lines()), parse_mode="html",
                                  buttons=app.bot_menu_buttons())
            elif low.startswith("/lang"):
                parts = text.split()
                if len(parts) > 1 and parts[1] in ("id", "en"):
                    await app.apply_language(parts[1])
                await event.reply(app.settings_text(), parse_mode="html",
                                  buttons=app.lang_buttons("mb"))
            elif low.startswith("/prefix"):
                parts = text.split()
                if len(parts) > 1 and 1 <= len(parts[1]) <= 2:
                    await app.apply_prefix(parts[1])
                await event.reply(app.settings_text(), parse_mode="html",
                                  buttons=app.prefix_buttons("mb"))
            elif low.startswith("/afk"):
                reason = text[4:].strip()
                if not app.afk().get("active"):
                    await app.toggle_afk(reason)
                await event.reply(app.bot_menu_text(), parse_mode="html",
                                  buttons=app.bot_menu_buttons())
            elif low.startswith("/unafk"):
                if app.afk().get("active"):
                    await app.toggle_afk()
                await event.reply(app.bot_menu_text(), parse_mode="html",
                                  buttons=app.bot_menu_buttons())
            elif low.startswith("/ping"):
                started = time.time()
                msg = await event.reply(tree("Ping", ["<code>…</code>"]),
                                        parse_mode="html")
                ms = (time.time() - started) * 1000
                await msg.edit(tree("Pong", [f"<code>{ms:.0f} ms</code>  •  {app.t('uptime')} <code>{app.uptime()}</code>"]), parse_mode="html")
            else:  # /start dan pesan lain dari pemilik = menu bot + logo
                await app.send_bot_menu(event)

    async def selftest(self):
        results = []
        results.append(f"plugins={len(self.registry.plugins)} "
                       f"commands={len(set(id(c) for c in self.registry.commands.values()))}")
        if self.registry.errors:
            results.append(f"plugin_errors={[e[0] for e in self.registry.errors]}")
        logo = self.logo_path()
        results.append(f"logo={'ok ' + self.logo_label() if logo.exists() else 'MISSING'}")
        if self.bot_me:
            try:
                res = await self.client.inline_query(self.bot_me.username, "help")
                msg = await res[0].click("me", hide_via=True)
                await msg.delete()
                results.append("inline help ok")
            except Exception as exc:
                results.append(f"inline help FAIL {exc}")
            try:
                async with self.client.conversation(self.bot_me.username, timeout=15) as conv:
                    sent = await conv.send_message("/start")
                    reply = await conv.get_response()
                    if not reply.photo:
                        raise RuntimeError("menu bot tanpa logo")
                    await reply.click(0)  # Status: edit caption foto menu
                    await sent.delete()
                    await reply.delete()
                results.append("bot menu ok")
            except Exception as exc:
                results.append(f"bot menu FAIL {exc}")
        print("selftest: " + " • ".join(results), flush=True)
        return results

    async def run(self, selftest=False):
        print(f"{PROJECT} v{__version__} starting…", flush=True)
        await self.client.start()
        self.me = await self.client.get_me()
        if self.bot:
            await self.bot.start(bot_token=self.config.bot_token)
            self.bot_me = await self.bot.get_me()
        self.register_handlers()
        if self.bot:
            # Sinkron profil di latar: jangan blokir status online.
            asyncio.create_task(self.sync_bot_profile())
        print(f"{PROJECT} v{__version__} online • {self.owner_label()} • "
              f"bahasa={self.lang} prefix={self.settings.prefix} • "
              f"plugins={len(self.registry.plugins)}", flush=True)
        if self.bot_me:
            print(f"bot assistant: @{self.bot_me.username} online "
                  f"(menu sendiri + inline help/pengaturan)", flush=True)
        for name, err in self.registry.errors:
            print(f"plugin error {name}: {err.splitlines()[-1] if err else ''}", flush=True)
        await self.log(f"{PROJECT} v{__version__}", [
            self.t('online'),
            f"{self.t('master_profile')}  {esc(self.owner_label())}",
            f"{self.t('plugins')}  <code>{len(self.registry.plugins)}</code>  •  "
            f"{self.t('commands')}  <code>{len(set(id(c) for c in self.registry.commands.values()))}</code>",
            f"{self.t('language')}  <code>{self.lang}</code>  •  "
            f"{self.t('prefix')}  <code>{esc(self.settings.prefix)}</code>",
        ])
        if selftest:
            await self.selftest()
        await self.client.run_until_disconnected()


def main():
    import sys
    app = MoorvemApp()
    asyncio.run(app.run(selftest="--selftest-once" in sys.argv))
