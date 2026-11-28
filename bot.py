import discord
from dotenv import load_dotenv
import os
load_dotenv()
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.command()
async def hinata(ctx):
    await ctx.send("Shouyou Hinata! O pequeno gigante! 🏐")

@bot.command()
async def kageyama(ctx):
    await ctx.send("Tobio Kageyama! O Rei da Corte! 👑")

bot.run(os.getenv("SECRETO"))