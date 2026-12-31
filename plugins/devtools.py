# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Alat developer aman — Moorvem Project (referensi pola Ultroid, kode original)."""
import json, platform, sys
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('devtools', 'Owner', 'Alat developer aman', 'Safe developer tools')
    @api.command("pyinfo", "Info Python server", "Server Python info", "pyinfo")
    async def pyinfo(ctx):
        await ctx.tree("🐍 Python", [f"🐍 {esc(sys.version.split()[0])}",
                                     f"💻 {esc(platform.system())} {esc(platform.machine())}"])

    @api.command("jsonfmt", "Rapikan JSON", "Format JSON", "jsonfmt <json>")
    async def jsonfmt(ctx):
        try:
            pretty = json.dumps(json.loads(ctx.argstr), indent=2, ensure_ascii=False)
        except Exception as exc:
            await ctx.error(str(exc))
            return
        await ctx.edit(f"<pre>{esc(pretty[:3500])}</pre>")
