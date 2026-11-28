import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='d!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

# Essa função carrega os arquivos da pasta cogs automaticamente
async def carregar_cogs():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            await bot.load_extension(f'cogs.{filename[:-3]}')

# Inicia o bot e carrega os cogs
@bot.event
async def setup_hook():
    await carregar_cogs()

bot.run(os.getenv("SECRETO"))