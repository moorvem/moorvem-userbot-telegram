# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Registry plugin Moorvem Project.

Pola referensi Ultroid (kategori Official/Addons/Inline/Owner, help inline),
kode ditulis ulang dari 0 untuk Moorvem Project.
"""
import importlib.util
import traceback
from dataclasses import dataclass, field
from pathlib import Path

from .config import ROOT

CATEGORIES = ("Official", "Addons", "Inline", "Owner")

# Menu help dipilah ringkas: 6 grup saja, bukan daftar panjang.
# (kunci, label_id, label_en, emoji, nama plugin)
GROUPS = (
    ("utama", "Utama", "Main", "⭐",
     "core afk moorvem help inline assistant bot button whisper"),
    ("grup", "Grup", "Group", "👥",
     "admintools antiflood autoban blacklist broadcast channel chats "
     "cleanaction delayspam filter forcesubscribe greetings locks mute "
     "nightmode nsfwfilter profanityfilter tag vctools warn"),
    ("media", "Media", "Media", "🎬",
     "audiotools autopic compressor converter downloadupload fileshare "
     "gdrive giftools imagetools logo mediatools pdftools resize "
     "stickertools stories twitter unsplash videotools webupload "
     "youtube ziptools"),
    ("teks", "Teks", "Text", "✍️",
     "aiwrapper beautify chatactions chatbot echo extra fakeaction "
     "fontgen glitch notes other polls schedule snips utilities words writer"),
    ("alat", "Alat", "Tools", "🛠",
     "calculator globaltools misc qrcode search specialtools tools weather"),
    ("owner", "Owner", "Owner", "👑",
     "database devtools pmpermit profile sudo usage userlogs variables"),
)
_GROUP_OF = {name: key for key, _id, _en, _e, names in GROUPS
             for name in names.split()}


def plugin_group(name):
    return _GROUP_OF.get(name, "alat")


@dataclass
class Command:
    name: str
    plugin: str
    category: str
    desc_id: str
    desc_en: str
    usage: str
    handler: object
    aliases: tuple = ()

    def desc(self, language):
        return self.desc_en if language == "en" else self.desc_id


@dataclass
class PluginInfo:
    name: str
    category: str
    desc_id: str
    desc_en: str
    commands: list = field(default_factory=list)

    def desc(self, language):
        return self.desc_en if language == "en" else self.desc_id


class Registry:
    def __init__(self):
        self.commands = {}      # name/alias -> Command
        self.plugins = {}       # name -> PluginInfo
        self.watchers = []      # (plugin, handler)
        self.errors = []

    def plugin_api(self, name, category, desc_id, desc_en):
        if name not in self.plugins:
            self.plugins[name] = PluginInfo(name, category, desc_id, desc_en)
        return PluginAPI(self, self.plugins[name])

    def add_command(self, cmd: Command):
        self.commands[cmd.name] = cmd
        for alias in cmd.aliases:
            self.commands[alias] = cmd
        info = self.plugins[cmd.plugin]
        if cmd not in info.commands:
            info.commands.append(cmd)

    def load_folder(self, folder: Path, default_category: str):
        if not folder.exists():
            return
        for path in sorted(folder.glob("*.py")):
            if path.name.startswith("__"):
                continue
            mod_name = f"moorvem_{folder.name}_{path.stem}"
            try:
                spec = importlib.util.spec_from_file_location(mod_name, path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                register = getattr(module, "register", None)
                if register:
                    register(self, default_category)
            except Exception:
                self.errors.append((path.name, traceback.format_exc(limit=3)))

    def load_all(self):
        self.load_folder(ROOT / "plugins", "Official")
        self.load_folder(ROOT / "addons", "Addons")
        return self

    def by_category(self, category):
        return [p for p in sorted(self.plugins.values(), key=lambda x: x.name)
                if p.category == category]

    def by_group(self, group):
        return [p for p in sorted(self.plugins.values(), key=lambda x: x.name)
                if plugin_group(p.name) == group]


class PluginAPI:
    def __init__(self, registry: Registry, info: PluginInfo):
        self.registry = registry
        self.info = info

    def command(self, name, desc_id, desc_en, usage="", aliases=()):
        def deco(handler):
            self.registry.add_command(Command(
                name=name, plugin=self.info.name, category=self.info.category,
                desc_id=desc_id, desc_en=desc_en, usage=usage or name,
                handler=handler, aliases=tuple(aliases)))
            return handler
        return deco

    def watcher(self, handler):
        self.registry.watchers.append((self.info.name, handler))
        return handler
