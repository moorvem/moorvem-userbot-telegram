# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Bersihkan pesan layanan grup — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('cleanaction', 'Official', 'Bersihkan pesan layanan grup', 'Clean group service messages')
    @api.command("cleanservice", "Auto-hapus pesan layanan", "Auto-delete service messages", "cleanservice on|off")
    async def cleanservice(ctx):
        cfg = ctx.store.get("cleanservice", {})
        chat = str(ctx.event.chat_id)
        cfg[chat] = bool(ctx.args and ctx.args[0].lower() == "on")
        ctx.store.set("cleanservice", cfg)
        await ctx.tree("🧹 Clean", [f"⚙️ {'ON' if cfg[chat] else 'OFF'}"])

    @api.watcher
    async def watch(app, event):
        if event.is_private or event.raw_text:
            return
        if app.store.get("cleanservice", {}).get(str(event.chat_id)):
            try:
                await event.delete()
            except Exception:
                pass
