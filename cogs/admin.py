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
    async def set_maestria(self, ctx, fundamento: str = None, nivel: int = None, membro: discord.Member = None):
        if fundamento is None or nivel is None or nivel < 0 or nivel > 10:
            await ctx.send("❌ **Uso:** `d!set <fundamento> <nivel 0-10> [@membro]`", delete_after=10)
            return

        fundamento = fundamento.lower()
        if fundamento not in FUNDAMENTOS_VALIDOS:
            await ctx.send("❌ Fundamento inválido. Escolha: saque, corte, bloqueio, rec, rec_saque ou levantamento.", delete_after=10)
            return

        alvo = membro or ctx.author
        atualizar_jogador(alvo.id, FUNDAMENTOS_VALIDOS[fundamento], nivel, exp=0)

        dado_base = 5 + nivel if fundamento == "saque" else 10 + (nivel * 3)

        embed = discord.Embed(
            title="**__⭑₊˚꒰ 🛠️ ꒱﹕ Maestria Atualizada!__**",
            description=(
                f"> *_⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, você definiu a maestria de **{fundamento.capitalize()}** de {alvo.mention} para o **Nível {nivel}**._*\n\n"
                f"**_꒰ 🎲 ꒱ - Novo Dado Base:_** *_{dado_base}_*"
            ),
            color=discord.Color.green()
        )
        await ctx.send(embed=embed)

    @commands.command(name="reset")
    @commands.has_permissions(administrator=True)
    async def reset_estado(self, ctx):
        import estado
        estado.resetar_match(ctx.channel.id)
        await ctx.send("✅ Estado do rally neste canal foi resetado.", delete_after=10)


async def setup(bot):
    await bot.add_cog(Admin(bot))