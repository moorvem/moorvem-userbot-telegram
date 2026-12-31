# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Perintah inti userbot — Moorvem Project (referensi pola Ultroid, kode original)."""
import os, sys, time
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('core', 'Owner', 'Perintah inti userbot', 'Core userbot commands')
    @api.command("ping", "Cek kecepatan respon", "Check response speed", "ping")
    async def ping(ctx):
        started = time.time()
        await ctx.tree("Ping", ["<code>…</code>"])
        ms = (time.time() - started) * 1000
        await ctx.tree("Pong", [f"<code>{ms:.0f} ms</code>  •  {ctx.t('uptime')} <code>{ctx.app.uptime()}</code>"])

    @api.command("status", "Status userbot", "Userbot status", "status")
    async def status(ctx):
        await ctx.tree(ctx.t('status'), ctx.app.status_lines())

    @api.command("restart", "Restart userbot", "Restart userbot", "restart")
    async def restart(ctx):
        await ctx.tree("Restart", [ctx.say("Sampai jumpa sebentar…", "Back in a moment…")])
        await ctx.app.log("Restart", [])
        os.execv(sys.executable, [sys.executable] + sys.argv)
