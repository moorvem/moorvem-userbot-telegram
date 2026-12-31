# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Buat polling — Moorvem Project (referensi pola Ultroid, kode original)."""
from telethon.tl.types import InputMediaPoll, Poll, PollAnswer
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('polls', 'Official', 'Buat polling', 'Create polls')
    @api.command("poll", "Buat polling", "Create a poll", "poll <tanya>|<opsi1>|<opsi2>")
    async def poll(ctx):
        parts = [p.strip() for p in ctx.argstr.split("|") if p.strip()]
        if len(parts) < 3:
            await ctx.tree(ctx.t("usage"), [f"<code>{esc(ctx.prefix)}poll tanya?|ya|tidak</code>"])
            return
        answers = [PollAnswer(text=opt, option=bytes([i])) for i, opt in enumerate(parts[1:11])]
        media = InputMediaPoll(poll=Poll(id=0, question=parts[0], answers=answers))
        await ctx.client.send_message(ctx.event.chat_id, file=media)
        await ctx.event.delete()
