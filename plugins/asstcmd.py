# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info bot assistant — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('assistant', 'Inline', 'Info bot assistant', 'Assistant bot info')
    @api.command("assistant", "Info bot assistant", "Assistant bot info", "assistant", aliases=("asst",))
    async def assistant(ctx):
        bot = f"@{ctx.app.bot_me.username}" if ctx.app.bot_me else "-"
        await ctx.tree("🤖 Assistant", [
            f"🤖 {esc(bot)}",
            ctx.say("Chat /start ke bot untuk atur otak userbot.",
                    "Send /start to the bot to control the userbot brain."),
            ctx.say("Inline hanya help + pengaturan.", "Inline only for help + settings."),
        ])
