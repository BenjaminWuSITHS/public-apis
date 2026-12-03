import os
import discord
from dotenv import load_dotenv

load_dotenv()
token = os.environ.get("TOKEN")

if not token:
    raise ValueError("No TOKEN found in environment variables.")


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in successfully as: {client.user} (ID: {client.user.id})")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.lower() == "hello":
        await message.channel.send("hello")

@client.command()
async def ping(ctx):
    await ctx.send("Pong!")