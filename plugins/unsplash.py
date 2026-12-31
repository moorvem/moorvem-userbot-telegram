# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Foto acak bebas — Moorvem Project (referensi pola Ultroid, kode original)."""
import random
from moorvem.plugin_helpers import fetch_bytes, tmp_path


def register(registry, default_category):
    api = registry.plugin_api('unsplash', 'Official', 'Foto acak bebas', 'Free random photo')
    @api.command("photo", "Foto acak", "Random photo", "photo", aliases=("unsplash",))
    async def photo(ctx):
        data = await fetch_bytes(f"https://picsum.photos/seed/{random.randint(1,99999)}/1080/1350")
        path = tmp_path("moorvem-photo.jpg")
        path.write_bytes(data)
        await ctx.send_file(path, "Photo")
        await ctx.tree("📷 Photo", [ctx.t("done")])
