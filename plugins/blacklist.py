# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Blacklist kata grup sendiri — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('blacklist', 'Official', 'Blacklist kata grup sendiri', 'Own-group word blacklist')
    @api.command("blacklist", "Atur blacklist kata", "Manage word blacklist", "blacklist add|del|list [kata]")
    async def blacklist(ctx):
        cfg = ctx.store.get("blacklist", {})
        chat = str(ctx.event.chat_id)
        words = cfg.get(chat, [])
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "add" and len(ctx.args) > 1:
            words = sorted(set(words + [" ".join(ctx.args[1:]).lower()]))
            cfg[chat] = words; ctx.store.set("blacklist", cfg)
        elif action == "del" and len(ctx.args) > 1:
            word = " ".join(ctx.args[1:]).lower()
            cfg[chat] = [w for w in words if w != word]; ctx.store.set("blacklist", cfg)
            words = cfg[chat]
        await ctx.tree("⛔ Blacklist", [esc(", ".join(words) or ctx.t("empty"))])

    @api.watcher
    async def watch(app, event):
        if event.is_private or not event.raw_text:
            return
        words = app.store.get("blacklist", {}).get(str(event.chat_id), [])
        if any(w in event.raw_text.lower() for w in words):
            try:
                await event.delete()
            except Exception:
                pass
