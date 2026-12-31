# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info channel/grup — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label


def register(registry, default_category):
    api = registry.plugin_api('channel', 'Official', 'Info channel/grup', 'Channel/group info')
    @api.command("channelinfo", "Info channel/grup ini", "This channel/group info", "channelinfo [@channel]")
    async def channelinfo(ctx):
        entity = await ctx.client.get_entity(ctx.args[0]) if ctx.args else await ctx.event.get_chat()
        lines = [f"📣 {esc(label(entity))}", f"🆔 <code>{entity.id}</code>"]
        if getattr(entity, "username", None):
            lines.append(f"🔗 @{esc(entity.username)}")
        if getattr(entity, "participants_count", None):
            lines.append(f"👥 {entity.participants_count}")
        await ctx.tree("📣 Channel", lines)
