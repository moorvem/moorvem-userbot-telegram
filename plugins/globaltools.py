# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info user global (tanpa gban massal) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label, target_user


def register(registry, default_category):
    api = registry.plugin_api('globaltools', 'Official', 'Info user global (tanpa gban massal)', 'Global user info (no mass gban)')
    @api.command("ginfo", "Info user", "User info", "ginfo [@user]")
    async def ginfo(ctx):
        user = await target_user(ctx) or ctx.app.me
        lines = [f"👤 {esc(label(user))}", f"🆔 <code>{user.id}</code>"]
        if getattr(user, "username", None):
            lines.append(f"🔗 @{esc(user.username)}")
        await ctx.tree("🌍 GInfo", lines)
