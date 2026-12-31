# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Cuaca kota — Moorvem Project (referensi pola Ultroid, kode original)."""
import urllib.parse
from moorvem.helpers import esc
from moorvem.plugin_helpers import fetch_json


def register(registry, default_category):
    api = registry.plugin_api('weather', 'Official', 'Cuaca kota', 'City weather')
    @api.command("weather", "Cuaca kota", "City weather", "weather <kota>", aliases=("cuaca",))
    async def weather(ctx):
        if not ctx.argstr:
            await ctx.tree(ctx.t("no_args"), [])
            return
        data = await fetch_json("https://wttr.in/" + urllib.parse.quote(ctx.argstr) + "?format=j1")
        current = data["current_condition"][0]
        await ctx.tree(f"🌤 {esc(ctx.argstr)}", [
            f"🌡 {current['temp_C']}°C • {esc(current['weatherDesc'][0]['value'])}",
            f"💧 {current['humidity']}% • 💨 {current['windspeedKmph']} km/h",
        ])
