# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Profil master user — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path
from moorvem.helpers import esc
from moorvem.plugin_helpers import label, target_user


def register(registry, default_category):
    api = registry.plugin_api('profile', 'Owner', 'Profil master user', 'Master user profile')
    @api.command("profile", "Lihat profil", "View profile", "profile [@user]")
    async def profile(ctx):
        user = await target_user(ctx) or ctx.app.me
        lines = [f"👤 {esc(label(user))}", f"🆔 <code>{user.id}</code>"]
        if getattr(user, "username", None):
            lines.append(f"🔗 @{esc(user.username)}")
        await ctx.tree(f"👤 {ctx.t('master_profile')}", lines)

    @api.command("setname", "Ganti nama profil master", "Change master profile name", "setname <nama>")
    async def setname(ctx):
        if not ctx.argstr:
            await ctx.tree(ctx.t("no_args"), [])
            return
        from telethon.tl.functions.account import UpdateProfileRequest
        await ctx.client(UpdateProfileRequest(first_name=ctx.argstr[:64]))
        await ctx.tree("👤 Profile", [f"✅ {esc(ctx.argstr)}"])

    @api.command("setbio", "Ganti bio profil master", "Change master profile bio", "setbio <bio>")
    async def setbio(ctx):
        from telethon.tl.functions.account import UpdateProfileRequest
        await ctx.client(UpdateProfileRequest(about=ctx.argstr[:70]))
        await ctx.tree("👤 Profile", [f"✅ {esc(ctx.argstr)}"])

    @api.command("setpic", "Foto profil dari media reply", "Profile photo from replied media", "setpic")
    async def setpic(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            from telethon.tl.functions.photos import UploadProfilePhotoRequest
            uploaded = await ctx.client.upload_file(str(path))
            await ctx.client(UploadProfilePhotoRequest(file=uploaded))
            await ctx.tree("👤 Profile", [ctx.t("done")])
        finally:
            Path(path).unlink(missing_ok=True)
