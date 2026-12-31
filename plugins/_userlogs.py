# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Log aktivitas userbot — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('userlogs', 'Owner', 'Log aktivitas userbot', 'Userbot activity logs')
    @api.command("logs", "Log terakhir userbot", "Recent userbot logs", "logs")
    async def logs(ctx):
        lines = ctx.app.log_lines[-5:] or [ctx.t("empty")]
        await ctx.tree("📋 Logs", [esc(x.replace(chr(10), " • "))[:220] for x in lines])
