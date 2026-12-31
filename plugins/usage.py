# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Pemakaian server — Moorvem Project (referensi pola Ultroid, kode original)."""
import os, resource, shutil
from moorvem.helpers import human_size


def register(registry, default_category):
    api = registry.plugin_api('usage', 'Owner', 'Pemakaian server', 'Server usage')
    @api.command("usage", "RAM/disk/uptime server", "Server RAM/disk/uptime", "usage")
    async def usage(ctx):
        ram = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        disk = shutil.disk_usage("/")
        await ctx.tree("📊 Usage", [
            f"🧠 RAM: {human_size(ram)}",
            f"💾 Disk: {human_size(disk.used)} / {human_size(disk.total)}",
            f"⏱ {ctx.t('uptime')}: {ctx.app.uptime()}",
        ])
