# Copyright (c) 2026 Moorvem Project (@moorvemdev)
"""Buat SESSION string Telethon secara lokal.

Jalankan di mesin/server sendiri. SESSION adalah kunci akun penuh:
jangan kirim ke chat, bot, atau orang lain.
"""
import asyncio
import getpass

from telethon import TelegramClient
from telethon.sessions import StringSession


async def main():
    api_id = int(input("API_ID: ").strip())
    api_hash = getpass.getpass("API_HASH: ").strip()
    client = TelegramClient(StringSession(), api_id, api_hash)
    await client.start()
    me = await client.get_me()
    print(f"\nLogin sebagai @{me.username or me.id}")
    print("SESSION (simpan di .env, jangan dibagikan):\n")
    print(client.session.save())
    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
