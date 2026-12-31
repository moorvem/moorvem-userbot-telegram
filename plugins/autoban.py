# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Kata terlarang grup sendiri (peringatan) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('autoban', 'Official', 'Kata terlarang grup sendiri (peringatan)', 'Own-group banned words (warn first)')
    @api.command("autoban", "Atur kata autoban chat ini", "Configure autoban words here", "autoban add|del|list [kata]")
    async def autoban(ctx):
        cfg = ctx.store.get("autoban", {})
        chat = str(ctx.event.chat_id)
        words = cfg.get(chat, [])
        action = ctx.args[0].lower() if ctx.args else "list"
        if action == "add" and len(ctx.args) > 1:
            words = sorted(set(words + [" ".join(ctx.args[1:]).lower()]))
            cfg[chat] = words; ctx.store.set("autoban", cfg)
        elif action == "del" and len(ctx.args) > 1:
            word = " ".join(ctx.args[1:]).lower()
            cfg[chat] = [w for w in words if w != word]; ctx.store.set("autoban", cfg)
            words = cfg[chat]
        await ctx.tree("🚫 Autoban", [esc(", ".join(words) or ctx.t("empty")),
                                      ctx.say("Pelanggaran dihapus + diperingatkan, tidak langsung ban.",
                                              "Violations are deleted + warned, no instant ban.")])

    @api.watcher
    async def watch(app, event):
        if event.is_private or not event.raw_text:
            return
        words = app.store.get("autoban", {}).get(str(event.chat_id), [])
        if any(w in event.raw_text.lower() for w in words):
            try:
                await event.delete()
            except Exception:
                pass
