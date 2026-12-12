import discord
from discord.ext import commands, tasks
import os
import traceback
from dotenv import load_dotenv
from action_log import registrar_acao
import estado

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
        self.limpeza_estado.start()

    @tasks.loop(hours=1)
    async def limpeza_estado(self):
        removidos = estado.limpar_inativos()
        if removidos:
            print(f'[LIMPEZA] {len(removidos)} canal(is) inativo(s) removido(s) do estado.')

    @limpeza_estado.before_loop
    async def before_limpeza(self):
        await self.wait_until_ready()

bot = MeuBot()

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    if isinstance(error, commands.MissingPermissions):
        await ctx.reply("❌ Você não tem permissão para usar este comando.", delete_after=8)
        return
    if isinstance(error, commands.BadArgument):
        await ctx.reply(f"❌ Argumento inválido: `{error}`", delete_after=8)
        return
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.reply(f"❌ Falta o argumento: `{error.param.name}`", delete_after=8)
        return
    if isinstance(error, commands.CommandOnCooldown):
        await ctx.reply(f"⏳ Calma! Tente de novo em `{error.retry_after:.1f}s`.", delete_after=5)
        return

    tb = "".join(traceback.format_exception(type(error), error, error.__traceback__))
    print(f'[ERRO COMANDO] {ctx.command} em {ctx.channel}:\n{tb}')

    try:
        registrar_acao("erro_comando", {
            "comando": str(ctx.command),
            "user_id": str(ctx.author.id),
            "channel_id": str(ctx.channel.id),
            "erro": repr(error),
            "traceback": tb,
        })
    except Exception:
        pass

    try:
        await ctx.reply("❌ Ocorreu um erro inesperado. A equipe foi notificada.", delete_after=8)
    except Exception:
        pass

bot.run(os.getenv("SECRETO"))