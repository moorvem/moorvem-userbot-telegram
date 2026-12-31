# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Tag satu user / admin (anti tagall massal) — Moorvem Project (referensi pola Ultroid, kode original)."""
from moorvem.helpers import esc
from moorvem.plugin_helpers import label, target_user


def register(registry, default_category):
    api = registry.plugin_api('tag', 'Official', 'Tag satu user / admin (anti tagall massal)', 'Tag one user / admins (no mass tagall)')
    @api.command("tag", "Tag satu user", "Tag one user", "tag [@user]")
    async def tag(ctx):
        user = await target_user(ctx)
        if not user:
            await ctx.tree(ctx.t("reply_user"), [])
            return
        mention = f'<a href="tg://user?id={user.id}">{esc(label(user))}</a>'
        await ctx.edit(mention)

    @api.command("tagadmins", "Tag admin grup ini", "Tag this group admins", "tagadmins")
    async def tagadmins(ctx):
        mentions = []
        async for user in ctx.client.iter_participants(ctx.event.chat_id, filter=None):
            perms = await ctx.client.get_permissions(ctx.event.chat_id, user.id)
            if perms.is_admin and not user.bot:
                mentions.append(f'<a href="tg://user?id={user.id}">{esc(label(user))}</a>')
            if len(mentions) >= 10:
                break
        await ctx.edit(" ".join(mentions) or ctx.t("empty"))

    @api.command("tagall", "Dimatikan anti-spam", "Disabled anti-spam", "tagall")
    async def tagall(ctx):
        await ctx.tree("🛡 Tagall", [ctx.t("anti_spam"),
                                     ctx.say("Pakai tagadmins bila perlu.", "Use tagadmins if needed.")])
