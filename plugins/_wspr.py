# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Pesan rahasia untuk satu user — Moorvem Project (referensi pola Ultroid, kode original)."""
import secrets
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('whisper', 'Inline', 'Pesan rahasia untuk satu user', 'Secret message for one user')
    @api.command("whisper", "Buat whisper untuk @user", "Create a whisper for @user", "whisper @user <teks>", aliases=("wspr",))
    async def whisper(ctx):
        if len(ctx.args) < 2:
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}whisper @user teks</code>"])
            return
        to, text = ctx.args[0].lstrip("@"), " ".join(ctx.args[1:])
        code = secrets.token_hex(4)
        whispers = ctx.store.get("whispers", {})
        whispers[code] = {"to": to, "text": text}
        ctx.store.set("whispers", whispers)
        bot = f"@{ctx.app.bot_me.username}" if ctx.app.bot_me else "bot assistant"
        await ctx.tree("🤫 Whisper", [
            f"👤 @{esc(to)}",
            ctx.say(f"Buka di {bot}:", f"Open in {bot}:"),
            f"<code>/whisper {code}</code>",
        ])
