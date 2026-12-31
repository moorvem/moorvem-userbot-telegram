# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Info dan teks PDF — Moorvem Project (referensi pola Ultroid, kode original)."""
from pathlib import Path
from moorvem.helpers import esc


def register(registry, default_category):
    api = registry.plugin_api('pdftools', 'Official', 'Info dan teks PDF', 'PDF info and text')
    @api.command("pdfinfo", "Info PDF reply", "Replied PDF info", "pdfinfo")
    async def pdfinfo(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(str(path))
            await ctx.tree("📕 PDF", [f"📄 {len(reader.pages)} " + ctx.say("halaman", "pages"),
                                       f"📄 {esc(Path(path).name)}"])
        finally:
            Path(path).unlink(missing_ok=True)

    @api.command("pdftext", "Ambil teks PDF reply", "Extract replied PDF text", "pdftext")
    async def pdftext(ctx):
        msg, path = await ctx.download_reply()
        if not path:
            await ctx.tree(ctx.t("reply_media"), [])
            return
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(str(path))
            text = "\n".join((p.extract_text() or "") for p in reader.pages[:3]).strip()
            await ctx.edit(f"<pre>{esc(text[:3500] or ctx.t('empty'))}</pre>")
        finally:
            Path(path).unlink(missing_ok=True)
