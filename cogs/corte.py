import discord
from discord.ext import commands
import time
import estado

class Corte(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="c")
    async def cortar(self, ctx):
        if ctx.author.id not in estado.TIMING_CORTE:
            await ctx.reply("❌ Você não pode cortar sem um levantamento ativo!")
            return

        dados = estado.TIMING_CORTE[ctx.author.id]
        tempo_que_foi_levantado = dados["timestamp"]
        janela_ideal = dados["janela_ideal"]
        
        # Calcula quanto tempo se passou desde o levantamento
        tempo_passado = time.time() - tempo_que_foi_levantado

        # Define a margem de erro (ex: se a janela é 3.5s, pode ser de 3s a 4s)
        margem_erro = 0.5 
        
        tempo_minimo = janela_ideal - margem_erro
        tempo_maximo = janela_ideal + margem_erro

        if tempo_passado < tempo_minimo:
            # Muito Rápido
            await ctx.reply(f"❌ **Muito rápido!** Você cortou em {tempo_passado:.1f}s, mas a janela era de {tempo_minimo}s a {tempo_maximo}s. O ataque foi bloqueado!")
        elif tempo_passado > tempo_maximo:
            # Muito Lento
            await ctx.reply(f"❌ **Muito lento!** Você cortou em {tempo_passado:.1f}s, mas a janela era de {tempo_minimo}s a {tempo_maximo}s. A bola já caiu!")
        else:
            # ACERTOU O TIMING
            await ctx.reply(f"💎 **PERFEITO!** Você cortou em {tempo_passado:.1f}s, dentro da janela de {janela_ideal}s. (Ação a ser implementada)")
            
        del estado.TIMING_CORTE[ctx.author.id]

async def setup(bot):
    await bot.add_cog(Corte(bot))