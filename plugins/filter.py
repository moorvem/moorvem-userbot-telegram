# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Filter kata kunci balas otomatis — Moorvem Project (referensi pola Ultroid, kode original)."""
import time
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('filter', 'Official', 'Filter kata kunci balas otomatis', 'Keyword auto-reply filter')
    @api.command("filter", "Atur filter kata kunci", "Manage keyword filters", "filter add|del|list [kata] [balasan]")
    async def filter_cmd(ctx):
        cfg = ctx.store.get("filters", {})
        chat = str(ctx.event.chat_id)
        items = cfg.get(chat, {})
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "add" and len(ctx.args) >= 3:
            items[ctx.args[1].lower()] = " ".join(ctx.args[2:])
            cfg[chat] = items; ctx.store.set("filters", cfg)
        elif action == "del" and len(ctx.args) >= 2:
            items.pop(ctx.args[1].lower(), None)
            cfg[chat] = items; ctx.store.set("filters", cfg)
        await ctx.tree("🔎 Filter", [esc(", ".join(sorted(items)) or ctx.t("empty"))])

    _last = {}

    @api.watcher
    async def watch(app, event):
        if event.is_private or not event.raw_text:
            return
        items = app.store.get("filters", {}).get(str(event.chat_id), {})
        for word, reply in items.items():
            if word in event.raw_text.lower():
                key = (event.chat_id, word)
                if time.time() - _last.get(key, 0) < 60:
                    return
                _last[key] = time.time()
                await event.reply(reply)
                return
