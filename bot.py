import discord
import requests
import os

TOKEN = os.getenv("DISCORD_TOKEN")
WEBHOOK_URL = os.getenv("WEBHOOK_URL")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    # 送信データ
    payload = {
        "username": str(message.author),
        "content": message.content,
        "channel": str(message.channel),
    }

    print("Sending:", payload)

    try:
        requests.post(WEBHOOK_URL, json=payload)
    except Exception as e:
        print("Error:", e)

client.run(TOKEN)
