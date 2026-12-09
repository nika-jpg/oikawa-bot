import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

class MeuBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix='d!', intents=intents, case_insensitive=True)

    async def setup_hook(self):
        for filename in os.listdir('./cogs'):
            if filename.endswith('.py') and not filename.startswith('__'):
                try:
                    await self.load_extension(f'cogs.{filename[:-3]}')
                    print(f'[COG] Carregado: {filename}')
                except Exception as e:
                    print(f'[ERRO] Falha ao carregar {filename}: {e}')

bot = MeuBot()

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

bot.run(os.getenv("SECRETO"))