# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Simpan media ke Saved Messages — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('fileshare', 'Official', 'Simpan media ke Saved Messages', 'Save media to Saved Messages')
    @api.command("share", "Teruskan media reply ke Saved", "Forward replied media to Saved", "share")
    async def share(ctx):
        msg = await ctx.reply_msg()
        if not msg or not msg.media:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        await ctx.client.forward_messages("me", msg)
        await ctx.tree("📤 Share", [ctx.say("Tersimpan di Saved Messages.",
                                             "Saved to Saved Messages.")])
