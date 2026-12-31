# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Ingatkan join channel (tanpa mute paksa) — Moorvem Project (referensi pola Ultroid, kode original)."""
import time
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('forcesubscribe', 'Official', 'Ingatkan join channel (tanpa mute paksa)', 'Remind to join channel (no forced mute)')
    @api.command("fsub", "Atur channel wajib join", "Set required channel", "fsub @channel|off")
    async def fsub(ctx):
        cfg = ctx.store.get("fsub", {})
        chat = str(ctx.event.chat_id)
        if ctx.args and ctx.args[0].lower() == "off":
            cfg.pop(chat, None)
        elif ctx.args:
            cfg[chat] = ctx.args[0]
        ctx.store.set("fsub", cfg)
        await ctx.tree("📣 ForceSub", [esc(cfg.get(chat, "OFF")),
                                        ctx.say("Hanya pengingat, tidak mute paksa.",
                                                "Reminder only, no forced mute.")])

    _last = {}

    @api.watcher
    async def watch(app, event):
        if event.is_private:
            return
        channel = app.store.get("fsub", {}).get(str(event.chat_id))
        if not channel:
            return
        key = (event.chat_id, event.sender_id)
        if time.time() - _last.get(key, 0) < 3600:
            return
        try:
            await app.client.get_permissions(channel, event.sender_id)
        except Exception:
            _last[key] = time.time()
            await event.reply(app.say(f"Join dulu {channel} ya.",
                                      f"Please join {channel} first."))
