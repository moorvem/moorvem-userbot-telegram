# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Sambutan member baru — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('greetings', 'Official', 'Sambutan member baru', 'New member greeting')
    @api.command("welcome", "Atur pesan sambutan", "Set welcome message", "welcome <teks>|off")
    async def welcome(ctx):
        cfg = ctx.store.get("welcome", {})
        chat = str(ctx.event.chat_id)
        if ctx.argstr.lower() == "off":
            cfg.pop(chat, None)
        elif ctx.argstr:
            cfg[chat] = ctx.argstr
        ctx.store.set("welcome", cfg)
        await ctx.tree("👋 Welcome", [esc(cfg.get(chat, "OFF"))])

    @api.watcher
    async def watch(app, event):
        text = app.store.get("welcome", {}).get(str(event.chat_id))
        if not text or event.is_private:
            return
        action = getattr(event.message, "action", None)
        if action and "ChatAddUser" in type(action).__name__:
            await event.reply(text)
