import discord
from discord.ext import commands

class BotoesSaque(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)

    @discord.ui.button(label="Simples", emoji="🥴", style=discord.ButtonStyle.primary)
    async def botao_simples(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu o **Saque Simples**!", ephemeral=True)

    @discord.ui.button(label="Complexo", emoji="🤓", style=discord.ButtonStyle.danger)
    async def botao_complexo(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu o **Saque Complexo**!", ephemeral=True)

class Saque(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="s")
    async def saque(self, ctx):
        embed = discord.Embed(
            description=(
                "> ⭑₊˚꒰🏹꒱﹕**Você se prepara para sacar.**\n\n"
                f"> ⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, a quadra prende a respiração. A bola está na sua mão e o saque define o ritmo do rally. A escolha é sua: jogar no seguro ou arriscar o saque matador. Lembre-se, as técnicas complexas exigem domínio prévio. Você tem 10 segundos para decidir.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 📌﹕ **Tipos de Saque**\n\n"
                "> ꒰🥴꒱ - **Simples:** O arroz com feijão. Sem efeitos, sem curvas, só a bola cruzando a rede. Se você tiver proficiência alta, ainda dá para mirar em um canto especifico da quadra, fazendo pressão no time adversário e tentando dessincronizar o ataque adversário.\n\n"
                "> ꒰🤓꒱ - **Complexo:** O saque que quebra padrões. Flutuante, viagem, jornada ou híbrido — todos caem aqui. Para escolher esta opção, você precisa ter a técnica aprendida e **8 níveis de Maestria** no fundamento.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 🎲﹕ **Tempo de Reação**\n\n"
                "> ꒰💬꒱ - **Atenção:** O cronômetro está rodando. Se a escolha não for feita em 10 segundos, a bola cai e o ponto vai direto pro time adversário.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url="https://i.postimg.cc/2j49Z6yX/hajime-(1).gif")
        
        view = BotoesSaque()
        await ctx.send(embed=embed, view=view)

# Essa função é obrigatória para o bot.py conseguir carregar esse arquivo
async def setup(bot):
    await bot.add_cog(Saque(bot))