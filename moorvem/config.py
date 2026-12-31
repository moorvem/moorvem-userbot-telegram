# Copyright (c) 2026 Moorvem Project (@moorvemdev)
import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_env(path: Path) -> dict:
    values = {}
    if path.exists():
        for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip('"').strip("'")
    return values


@dataclass
class Config:
    api_id: int
    api_hash: str
    session: str
    bot_token: str = ""
    log_channel: str = ""
    language: str = "id"
    prefix: str = "."
    # Profil master user (deployer). Copyright project tidak ikut berubah.
    owner_name: str = ""
    owner_username: str = ""
    # Logo bot: kosong = assets/logo.png bawaan. Bisa diganti user
    # lewat menu bot / perintah setlogo (tersimpan di data/).
    logo_path: str = ""
    # Setelah deploy/start, profil bot (nama, deskripsi, perintah,
    # foto logo) terisi otomatis. Set 0 untuk mematikan.
    auto_profile: bool = True

    @classmethod
    def load(cls) -> "Config":
        env = _load_env(ROOT / ".env")
        get = lambda k, d="": os.environ.get(k) or env.get(k, d)
        api_id = get("API_ID")
        if not api_id or not get("API_HASH") or not get("SESSION"):
            raise SystemExit("API_ID, API_HASH, SESSION wajib diisi di .env")
        return cls(
            api_id=int(api_id),
            api_hash=get("API_HASH"),
            session=get("SESSION"),
            bot_token=get("BOT_TOKEN"),
            log_channel=get("LOG_CHANNEL"),
            language=get("LANGUAGE", "id") if get("LANGUAGE", "id") in ("id", "en") else "id",
            prefix=get("PREFIX", ".") or ".",
            owner_name=get("OWNER_NAME"),
            owner_username=get("OWNER_USERNAME").lstrip("@"),
            logo_path=get("LOGO_PATH"),
            auto_profile=get("AUTO_PROFILE", "1") not in ("0", "false", "no"),
        )
