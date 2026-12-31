# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Chatbot aturan lokal (default mati) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('chatbot', 'Official', 'Chatbot aturan lokal (default mati)', 'Local rule chatbot (off by default)')
    @api.command("chatbot", "Nyalakan/matikan chatbot chat ini", "Toggle chatbot here", "chatbot on|off")
    async def chatbot(ctx):
        cfg = ctx.store.get("chatbot", {})
        chat = str(ctx.event.chat_id)
        cfg[chat] = bool(ctx.args and ctx.args[0].lower() == "on")
        ctx.store.set("chatbot", cfg)
        await ctx.tree("🤖 Chatbot", [f"⚙️ {'ON' if cfg[chat] else 'OFF'}",
                                      ctx.say("Hanya balas saat di-mention.", "Only replies when mentioned.")])

    @api.watcher
    async def watch(app, event):
        if event.is_private or not getattr(event.message, "mentioned", False):
            return
        if not app.store.get("chatbot", {}).get(str(event.chat_id)):
            return
        await event.reply(app.say("Halo! Pemilik sedang tidak di sini.",
                                  "Hi! The owner is not here right now."))
