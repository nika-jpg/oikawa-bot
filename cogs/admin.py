import discord
from discord.ext import commands
from database import obter_jogador, atualizar_jogador

FUNDAMENTOS_VALIDOS = {
    "saque": "maestria_saque", 
    "corte": "maestria_corte", 
    "bloqueio": "maestria_bloqueio",
    "rec": "maestria_rec", 
    "rec_saque": "maestria_rec_saque", 
    "levantamento": "maestria_levantamento"
}

class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="set")
    @commands.has_permissions(administrator=True)
    async def set_maestria(self, ctx, fundamento: str = None, nivel: int = None):
        if fundamento is None or nivel is None or nivel < 0 or nivel > 10:
            await ctx.send("❌ **Uso:** `d!set <fundamento> <nivel 0-10>`", delete_after=10)
            return
        
        fundamento = fundamento.lower()
        if fundamento not in FUNDAMENTOS_VALIDOS:
            await ctx.send("❌ Fundamento inválido. Escolha: saque, corte, bloqueio, rec, rec_saque ou levantamento.", delete_after=10)
            return
        
        atualizar_jogador(ctx.author.id, FUNDAMENTOS_VALIDOS[fundamento], nivel)
        
        # Lógica corrigida para calcular o dado exato
        if fundamento == "saque":
            dado_base = 10 + (nivel // 2) # Nvl 10 -> d15
        else:
            dado_base = 10 + (nivel * 3)  # Nvl 10 -> d40
        
        embed = discord.Embed(
            title="⭑₊˚꒰ 🛠️ ꒱﹕ Maestria Atualizada!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, você definiu a maestria de **{fundamento.capitalize()}** para o **Nível {nivel}**.\n\n"
                f"**꒰ 🎲 ꒱ -** __``Novo Dado Base:``__ *1d{dado_base}*"
            ),
            color=discord.Color.green()
        )
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Admin(bot))