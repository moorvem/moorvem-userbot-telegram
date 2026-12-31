# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Preview broadcast (anti-spam) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('broadcast', 'Official', 'Preview broadcast (anti-spam)', 'Broadcast preview (anti-spam)')
    @api.command("broadcast", "Preview saja, tidak kirim massal", "Preview only, no mass send", "broadcast <teks>")
    async def broadcast(ctx):
        await ctx.tree("📣 Broadcast", [
            esc(ctx.argstr or ctx.t("empty")),
            f"🛡 {ctx.t('anti_spam')}",
            ctx.say("Kirim manual ke chat tujuan saja.", "Send manually to the target chat only."),
        ])
