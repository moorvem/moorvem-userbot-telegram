# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Filter kata NSFW grup sendiri — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('nsfwfilter', 'Official', 'Filter kata NSFW grup sendiri', 'Own-group NSFW word filter')
    @api.command("nsfwfilter", "Atur filter NSFW chat ini", "Configure NSFW filter here", "nsfwfilter on|off")
    async def nsfwfilter(ctx):
        cfg = ctx.store.get("nsfwfilter", {})
        chat = str(ctx.event.chat_id)
        cfg[chat] = bool(ctx.args and ctx.args[0].lower() == "on")
        ctx.store.set("nsfwfilter", cfg)
        await ctx.tree("🔞 NSFW Filter", [f"⚙️ {'ON' if cfg[chat] else 'OFF'}",
                                           ctx.say("Filter kata saja, bukan deteksi gambar.",
                                                   "Word filter only, not image detection.")])

    WORDS = ("porn", "bokep", "sex video", "onlyfans")

    @api.watcher
    async def watch(app, event):
        if event.is_private or not event.raw_text:
            return
        if not app.store.get("nsfwfilter", {}).get(str(event.chat_id)):
            return
        if any(w in event.raw_text.lower() for w in WORDS):
            try:
                await event.delete()
            except Exception:
                pass
