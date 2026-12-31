# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Filter kata kasar grup sendiri — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('profanityfilter', 'Official', 'Filter kata kasar grup sendiri', 'Own-group profanity filter')
    @api.command("profanity", "Atur filter kata kasar", "Configure profanity filter", "profanity on|off")
    async def profanity(ctx):
        cfg = ctx.store.get("profanity", {})
        chat = str(ctx.event.chat_id)
        cfg[chat] = bool(ctx.args and ctx.args[0].lower() == "on")
        ctx.store.set("profanity", cfg)
        await ctx.tree("🤬 Profanity", [f"⚙️ {'ON' if cfg[chat] else 'OFF'}"])

    WORDS = ("anjing", "bangsat", "kontol", "memek", "fuck", "shit")

    @api.watcher
    async def watch(app, event):
        if event.is_private or not event.raw_text:
            return
        if not app.store.get("profanity", {}).get(str(event.chat_id)):
            return
        if any(w in event.raw_text.lower() for w in WORDS):
            try:
                await event.delete()
            except Exception:
                pass
