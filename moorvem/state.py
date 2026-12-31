# Copyright (c) 2026 Moorvem Project (@moorvemdev)
import json
import threading
from pathlib import Path

from .config import ROOT

DATA = ROOT / "data"


class JsonStore:
    """Penyimpanan JSON sederhana per namespace (pengganti database eksternal)."""

    def __init__(self, name: str):
        DATA.mkdir(parents=True, exist_ok=True)
        self.path = DATA / f"{name}.json"
        self.lock = threading.Lock()
        self.data = {}
        if self.path.exists():
            try:
                self.data = json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                self.data = {}

    def save(self):
        with self.lock:
            tmp = self.path.with_suffix(".tmp")
            tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")
            tmp.replace(self.path)

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value):
        self.data[key] = value
        self.save()

    def delete(self, key):
        self.data.pop(key, None)
        self.save()


class Settings:
    def __init__(self, default_language="id", default_prefix="."):
        self.store = JsonStore("settings")
        self.language = self.store.get("language", default_language)
        if self.language not in ("id", "en"):
            self.language = "id"
        self.prefix = self.store.get("prefix", default_prefix) or "."

    def set_language(self, language: str):
        self.language = language
        self.store.set("language", language)

    def set_prefix(self, prefix: str):
        self.prefix = prefix
        self.store.set("prefix", prefix)

    @property
    def logo_custom(self) -> bool:
        return bool(self.store.get("logo_custom"))

    def set_logo_custom(self, custom: bool):
        self.store.set("logo_custom", bool(custom))
        # Logo berubah -> foto profil bot wajib diunggah ulang.
        self.store.delete("bot_logo_hash")
