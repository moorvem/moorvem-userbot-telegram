# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Contoh plugin — tidak dimuat sebagai plugin aktif.

Salin pola ini ke plugins/namaplugin.py (Official) atau
addons/namaplugin.py (Addons):

    from moorvem.helpers import esc

    def register(registry, default_category):
        api = registry.plugin_api("namaplugin", default_category,
                                  "Deskripsi Indonesia", "English description")

        @api.command("halo", "Sapa", "Greet", "halo [nama]")
        async def halo(ctx):
            await ctx.tree("Halo", [esc(ctx.argstr or "Moorvem")])
"""
