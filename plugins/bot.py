# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info bot assistant — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('bot', 'Inline', 'Info bot assistant', 'Assistant bot information')
    @api.command("botinfo", "Info bot assistant", "Assistant bot info", "botinfo")
    async def botinfo(ctx):
        bot = ctx.app.bot_me
        await ctx.tree("🤖 Bot", [
            f"🤖 @{esc(bot.username) if bot else '-'}",
            f"👤 {ctx.t('master_profile')}: {esc(ctx.app.owner_label())}",
            ctx.say("Menu sendiri di chat bot: /start", "Own menu in bot chat: /start"),
        ])
