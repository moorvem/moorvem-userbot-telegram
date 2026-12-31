# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Anti-flood grup sendiri — Moorvem Project (referensi pola Ultroid, kode original)."""
import time
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('antiflood', 'Official', 'Anti-flood grup sendiri', 'Own-group anti-flood')
    @api.command("antiflood", "Atur anti-flood chat ini", "Configure anti-flood here", "antiflood on|off|[limit]")
    async def antiflood(ctx):
        cfg = ctx.store.get("antiflood", {})
        chat = str(ctx.event.chat_id)
        arg = ctx.args[0].lower() if ctx.args else ""
        if arg == "off":
            cfg.pop(chat, None)
        elif arg.isdigit():
            cfg[chat] = max(3, min(int(arg), 20))
        else:
            cfg[chat] = cfg.get(chat, 5)
        ctx.store.set("antiflood", cfg)
        await ctx.tree("🌊 Antiflood", [f"⚙️ {esc(cfg.get(chat, 'OFF'))} / 10s"])

    _hits = {}

    @api.watcher
    async def watch(app, event):
        if event.is_private:
            return
        limit = app.store.get("antiflood", {}).get(str(event.chat_id))
        if not limit:
            return
        key = (event.chat_id, event.sender_id)
        now = time.time()
        _hits[key] = [x for x in _hits.get(key, []) if now - x < 10] + [now]
        if len(_hits[key]) > limit:
            try:
                await event.delete()
            except Exception:
                pass
