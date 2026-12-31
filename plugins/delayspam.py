# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Spam terjadwal dimatikan (anti-spam) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('delayspam', 'Official', 'Spam terjadwal dimatikan (anti-spam)', 'Delayed spam disabled (anti-spam)')
    @api.command("delayspam", "Dimatikan demi keamanan akun", "Disabled for account safety", "delayspam")
    async def delayspam(ctx):
        await ctx.tree("🛡 Delayspam", [ctx.t("anti_spam"),
                                        ctx.say("Pakai schedule untuk satu pesan terjadwal.",
                                                "Use schedule for one scheduled message.")])
