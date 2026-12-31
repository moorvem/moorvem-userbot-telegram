# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Izin PM dari orang asing — Moorvem Project (referensi pola Ultroid, kode original)."""
import time
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('pmpermit', 'Official', 'Izin PM dari orang asing', 'PM permit for strangers')
    @api.command("pmpermit", "Atur izin PM", "Configure PM permit", "pmpermit on|off|approve|block")
    async def pmpermit(ctx):
        cfg = ctx.store.get("pmpermit", {"on": False, "approved": []})
        action = ctx.args[0].lower() if ctx.args else ""
        if action in ("on", "off"):
            cfg["on"] = action == "on"
        elif action in ("approve", "block"):
            user = await ctx.reply_user()
            if user:
                approved = set(cfg.get("approved", []))
                (approved.add if action == "approve" else approved.discard)(user.id)
                cfg["approved"] = sorted(approved)
        ctx.store.set("pmpermit", cfg)
        await ctx.tree("✉️ PM Permit", [f"⚙️ {'ON' if cfg.get('on') else 'OFF'}",
                                         f"✅ {len(cfg.get('approved', []))} approved"])

    _last = {}

    @api.watcher
    async def watch(app, event):
        if not event.is_private:
            return
        cfg = app.store.get("pmpermit", {})
        if not cfg.get("on") or event.sender_id in cfg.get("approved", []):
            return
        if app.bot_me and event.sender_id == app.bot_me.id:
            return
        if time.time() - _last.get(event.sender_id, 0) < 3600:
            return
        _last[event.sender_id] = time.time()
        await event.reply(app.say("Halo, tunggu izin pemilik dulu ya.",
                                  "Hi, please wait for the owner's permission."))
