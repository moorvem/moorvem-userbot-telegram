# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info voice chat — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label


def register(registry, default_category):
    api = registry.plugin_api('vctools', 'Official', 'Info voice chat', 'Voice chat info')
    @api.command("vcinfo", "Info voice chat grup ini", "This group voice chat info", "vcinfo")
    async def vcinfo(ctx):
        chat = await ctx.event.get_chat()
        call = getattr(chat, "call", None)
        await ctx.tree("🎙 Voice Chat", [
            f"💬 {esc(label(chat))}",
            ctx.say("Voice chat aktif." if call else "Tidak ada voice chat aktif.",
                    "Voice chat is active." if call else "No active voice chat."),
        ])
