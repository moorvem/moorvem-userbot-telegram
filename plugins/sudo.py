# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Kontrol hanya master user — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('sudo', 'Owner', 'Kontrol hanya master user', 'Master-user-only control')
    @api.command("sudo", "Status sudo (hanya master)", "Sudo status (master only)", "sudo")
    async def sudo(ctx):
        await ctx.tree("👑 Sudo", [
            f"👤 {ctx.t('master_profile')}: {esc(ctx.app.owner_label())}",
            ctx.say("User lain tidak bisa mengendalikan userbot ini.",
                    "Other users cannot control this userbot."),
        ])
