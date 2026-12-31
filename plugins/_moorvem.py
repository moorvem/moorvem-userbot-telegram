# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info Moorvem Project dan copyright — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem import COPYRIGHT_LINE, GITHUB_URL, PROJECT, __version__
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('moorvem', 'Owner', 'Info Moorvem Project dan copyright', 'Moorvem Project info and copyright')
    @api.command("moorvem", "Info project + copyright", "Project info + copyright", "moorvem", aliases=("alive", "version"))
    async def moorvem(ctx):
        from moorvem.helpers import tree as _tree
        caption = _tree(f"{PROJECT} v{__version__}", [
            f"{ctx.t('online')}  •  <code>{ctx.app.uptime()}</code>",
            f"{ctx.t('master_profile')}  {esc(ctx.app.owner_label())}",
            f"{ctx.t('plugins')}  <code>{len(ctx.app.registry.plugins)}</code>",
            f"GitHub  <a href=\"{GITHUB_URL}\">moorvem/moorvem-userbot-telegram</a>",
        ], footer=COPYRIGHT_LINE)
        logo = ctx.app.logo_path()
        if logo.exists():
            await ctx.client.send_file(ctx.event.chat_id, str(logo),
                                       caption=caption, parse_mode="html",
                                       reply_to=ctx.event.id)
            await ctx.event.delete()
        else:
            await ctx.edit(caption)

    @api.command("botlogo", "Lihat logo bot aktif", "Show active bot logo", "botlogo")
    async def botlogo(ctx):
        await ctx.send_file(ctx.app.logo_path(), ctx.app.logo_text())

    @api.command("setlogo", "Ganti logo bot (reply foto)", "Change bot logo (reply to a photo)", "setlogo")
    async def setlogo(ctx):
        from pathlib import Path
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("logo"), [ctx.t("logo_hint")])
            return
        try:
            await ctx.app.set_logo(path)
        finally:
            Path(path).unlink(missing_ok=True)
        await ctx.tree(ctx.t("logo"), [ctx.t("logo_changed")])

    @api.command("resetlogo", "Logo bot kembali bawaan Moorvem", "Reset bot logo to Moorvem default", "resetlogo")
    async def resetlogo(ctx):
        await ctx.app.reset_logo()
        await ctx.tree(ctx.t("logo"), [ctx.t("logo_reset")])

    @api.command("copyright", "Tampilkan copyright project", "Show project copyright", "copyright")
    async def copyright_cmd(ctx):
        await ctx.tree("© Copyright", [
            COPYRIGHT_LINE,
            f"GitHub  <a href=\"{GITHUB_URL}\">moorvem/moorvem-userbot-telegram</a>",
            ctx.say("Tetap untuk semua deployer. Profil milik master user.",
                    "Fixed for every deployer. Profile belongs to the master user."),
        ])
