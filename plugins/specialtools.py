# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""UUID, password, hash — Moorvem Project (referensi pola Ultroid, kode original)."""
import hashlib, secrets, string, uuid
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('specialtools', 'Official', 'UUID, password, hash', 'UUID, password, hash')
    @api.command("uuid", "Buat UUID", "Generate UUID", "uuid")
    async def uuid_cmd(ctx):
        await ctx.tree("🆔 UUID", [f"<code>{uuid.uuid4()}</code>"])

    @api.command("password", "Buat password acak", "Generate random password", "password [panjang]")
    async def password(ctx):
        length = int(ctx.args[0]) if ctx.args and ctx.args[0].isdigit() else 16
        length = max(8, min(length, 64))
        alphabet = string.ascii_letters + string.digits + "!@#$%"
        await ctx.tree("🔐 Password", [f"<code>{esc(''.join(secrets.choice(alphabet) for _ in range(length)))}</code>"])

    @api.command("hash", "Hash SHA-256 teks", "SHA-256 hash of text", "hash <teks>")
    async def hash_cmd(ctx):
        digest = hashlib.sha256(ctx.argstr.encode()).hexdigest()
        await ctx.tree("🔏 Hash", [f"<code>{digest}</code>"])
