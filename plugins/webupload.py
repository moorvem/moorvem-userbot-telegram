# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info URL web — Moorvem Project (referensi pola Ultroid, kode original)."""
import urllib.request, asyncio
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('webupload', 'Official', 'Info URL web', 'Web URL info')
    @api.command("webinfo", "Info header URL", "URL header info", "webinfo <url>")
    async def webinfo(ctx):
        if not ctx.args or not ctx.args[0].startswith("http"):
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}webinfo https://…</code>"])
            return
        def head():
            req = urllib.request.Request(ctx.args[0], method="HEAD",
                                         headers={"User-Agent": "MoorvemProject/1.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.status, resp.headers.get("Content-Type", "-"), resp.headers.get("Content-Length", "-")
        status, ctype, length = await asyncio.get_running_loop().run_in_executor(None, head)
        await ctx.tree("🌐 Web", [f"✅ {status}", f"🧾 {esc(ctype)}", f"💾 {esc(length)}"])
