# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Cari Wikipedia dan link pencarian — Moorvem Project (referensi pola Ultroid, kode original)."""
import urllib.parse
from moorvem.helpers import esc
from moorvem.plugin_helpers import fetch_json


def register(registry, default_category):
    api = registry.plugin_api('search', 'Official', 'Cari Wikipedia dan link pencarian', 'Wikipedia search and search links')
    @api.command("wiki", "Ringkasan Wikipedia", "Wikipedia summary", "wiki <topik>")
    async def wiki(ctx):
        if not ctx.argstr:
            await ctx.tree(ctx.t("no_args"), [])
            return
        lang = "id" if ctx.lang == "id" else "en"
        url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(ctx.argstr)
        data = await fetch_json(url)
        await ctx.tree(f"📚 {esc(data.get('title', ctx.argstr))}",
                       [esc((data.get("extract") or ctx.t("empty"))[:800])])

    @api.command("search", "Link pencarian web", "Web search links", "search <query>")
    async def search(ctx):
        q = urllib.parse.quote(ctx.argstr)
        await ctx.tree("🔎 Search", [
            f'<a href="https://duckduckgo.com/?q={q}">DuckDuckGo</a>',
            f'<a href="https://www.google.com/search?q={q}">Google</a>',
        ])
