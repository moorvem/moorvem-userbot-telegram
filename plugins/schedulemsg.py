# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Satu pesan terjadwal — Moorvem Project (referensi pola Ultroid, kode original)."""
import asyncio
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('schedule', 'Official', 'Satu pesan terjadwal', 'One scheduled message')
    @api.command("schedule", "Jadwalkan satu pesan", "Schedule one message", "schedule <menit> <teks>")
    async def schedule(ctx):
        if len(ctx.args) < 2 or not ctx.args[0].isdigit():
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}schedule 5 halo</code>"])
            return
        minutes = max(1, min(int(ctx.args[0]), 10080))
        text = " ".join(ctx.args[1:])
        chat_id = ctx.event.chat_id
        async def job():
            await asyncio.sleep(minutes * 60)
            await ctx.client.send_message(chat_id, text)
        task = asyncio.create_task(job())
        ctx.app.tasks[id(task)] = task
        await ctx.tree("⏰ Schedule", [f"⏱ {minutes} " + ctx.say("menit", "minutes"),
                                       esc(text)])

    @api.command("schedules", "Pesan terjadwal aktif", "Active scheduled messages", "schedules")
    async def schedules(ctx):
        active = [t for t in ctx.app.tasks.values() if not t.done()]
        await ctx.tree("⏰ Schedule", [f"⏱ {len(active)} active"])
