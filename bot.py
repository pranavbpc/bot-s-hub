import discord
from discord.ext import tasks, commands
from datetime import time

CHANNEL_ID = 1137387006314426540  # Bot’s Hub channel

bot = commands.Bot(intents=discord.Intents.default())

@tasks.loop(time=time(hour=18, minute=0, tzinfo=None))
async def daily_message():
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("Hi bots")

@bot.event
async def on_ready():
    daily_message.start()

bot.run("1137387006314426540 ")
