# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Foto profil dari media reply — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path


def register(registry, default_category):
    api = registry.plugin_api('autopic', 'Official', 'Foto profil dari media reply', 'Profile photo from replied media')
    @api.command("autopic", "Jadikan foto reply foto profil", "Set replied photo as profile photo", "autopic")
    async def autopic(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            from telethon.tl.functions.photos import UploadProfilePhotoRequest
            uploaded = await ctx.client.upload_file(str(path))
            await ctx.client(UploadProfilePhotoRequest(file=uploaded))
            await ctx.tree("🖼 Autopic", [ctx.t("done"),
                                          ctx.say("Profil milik master user.", "Profile belongs to the master user.")])
        finally:
            Path(path).unlink(missing_ok=True)
