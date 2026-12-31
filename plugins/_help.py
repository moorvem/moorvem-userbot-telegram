# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Bantuan inline kategori plugin — Moorvem Project (referensi pola Ultroid, kode original)."""
import difflib

from moorvem import COPYRIGHT_LINE
from moorvem.helpers import esc
from moorvem.registry import GROUPS


def _group_lines(ctx):
    lines = []
    for key, _id, _en, _e, _n in GROUPS:
        count = len(ctx.app.registry.by_group(key))
        if count:
            emoji, label = ctx.app.group_label(key)
            lines.append(f"{emoji} {esc(label)}  <code>{count}</code>")
    return lines


def register(registry, default_category):
    api = registry.plugin_api('help', 'Inline', 'Bantuan inline kategori plugin', 'Inline plugin category help')

    @api.command("help", "Help inline kategori", "Inline category help", "help [plugin]", aliases=("menu",))
    async def help_cmd(ctx):
        if ctx.args:
            name = ctx.args[0].lower()
            info = ctx.app.registry.plugins.get(name)
            if not info:
                cmd = ctx.app.registry.commands.get(name)
                if cmd:
                    info = ctx.app.registry.plugins[cmd.plugin]
            if info:
                await ctx.edit(ctx.app.plugin_text(info.name))
                return
            close = difflib.get_close_matches(name, list(ctx.app.registry.plugins), n=1)
            lines = [esc(name)]
            if close:
                lines.append(f"{ctx.t('did_you_mean')}: <code>{esc(ctx.prefix)}help {esc(close[0])}</code>")
            await ctx.tree(ctx.t("not_found"), lines)
            return
        if await ctx.app.send_inline(ctx.event, "help"):
            return
        # Fallback teks: ringkas per grup saja. Menu inti, copyright halus di sini.
        await ctx.tree(ctx.t("help_title"), _group_lines(ctx), footer=COPYRIGHT_LINE, style="tree")

    @api.command("plugins", "Ringkasan plugin per kategori", "Plugin summary by category", "plugins")
    async def plugins_cmd(ctx):
        lines = _group_lines(ctx)
        lines.append(f"<code>{esc(ctx.prefix)}help</code>")
        await ctx.tree(f"🧩 {ctx.t('plugins')}", lines)
