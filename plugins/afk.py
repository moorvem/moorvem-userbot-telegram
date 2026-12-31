# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Mode AFK balas otomatis — Moorvem Project (referensi pola Ultroid, kode original)."""
import time
from moorvem.helpers import esc, human_duration


def register(registry, default_category):
    api = registry.plugin_api('afk', 'Official', 'Mode AFK balas otomatis', 'AFK auto-reply mode')
    @api.command("afk", "Aktifkan AFK", "Enable AFK", "afk [alasan]")
    async def afk(ctx):
        if not ctx.app.afk().get("active"):
            await ctx.app.toggle_afk(ctx.argstr)
        await ctx.tree(f"💤 {ctx.t('afk_on')}",
                       [f"💬 {esc(ctx.argstr)}"] if ctx.argstr else [])

    @api.command("unafk", "Matikan AFK", "Disable AFK", "unafk", aliases=("back",))
    async def unafk(ctx):
        since = ctx.app.afk().get("since", time.time())
        if ctx.app.afk().get("active"):
            await ctx.app.toggle_afk()
        await ctx.tree(f"👋 {ctx.t('afk_off')}",
                       [f"⏱ {ctx.t('duration')}: {human_duration(time.time() - since)}"])
