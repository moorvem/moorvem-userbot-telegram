# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Buat dan baca QR code — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path
from moorvem.helpers import esc
from moorvem.plugin_helpers import tmp_path


def register(registry, default_category):
    api = registry.plugin_api('qrcode', 'Official', 'Buat dan baca QR code', 'Create and read QR codes')
    @api.command("qr", "Buat QR dari teks", "Make QR from text", "qr <teks>")
    async def qr(ctx):
        if not ctx.argstr:
            await ctx.tree(ctx.t("no_args"), [])
            return
        import qrcode
        path = tmp_path("moorvem-qr.png")
        qrcode.make(ctx.argstr).save(path)
        await ctx.send_file(path, "QR")
        await ctx.tree("🔳 QR", [ctx.t("done")])

    @api.command("qrread", "Baca QR gambar reply", "Read replied QR image", "qrread")
    async def qrread(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            import cv2
            data, _points, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(path)))
            await ctx.tree("🔳 QR", [esc(data or ctx.t("empty"))])
        finally:
            Path(path).unlink(missing_ok=True)
