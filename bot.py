import discord
from discord.ext import commands

# --- TELA 2: BOTÕES DE MODALIDADE (2v2, 3v3, etc) ---
class BotoesModalidade(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)

    @discord.ui.button(label="2v2", emoji="2️⃣", style=discord.ButtonStyle.primary)
    async def botao_2v2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu a modalidade **2v2**! (Ação a ser implementada)", ephemeral=True)

    @discord.ui.button(label="3v3", emoji="3️⃣", style=discord.ButtonStyle.primary)
    async def botao_3v3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu a modalidade **3v3**! (Ação a ser implementada)", ephemeral=True)

    @discord.ui.button(label="4v4", emoji="4️⃣", style=discord.ButtonStyle.primary)
    async def botao_4v4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu a modalidade **4v4**! (Ação a ser implementada)", ephemeral=True)

    @discord.ui.button(label="6v6", emoji="6️⃣", style=discord.ButtonStyle.primary)
    async def botao_6v6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu a modalidade **6v6**! (Ação a ser implementada)", ephemeral=True)


# --- TELA 1: BOTÕES DE SIMPLES E COMPLEXO ---
class BotoesSaque(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)

    @discord.ui.button(label="Simples", emoji="🥴", style=discord.ButtonStyle.primary)
    async def botao_simples(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed_modalidade = discord.Embed(
            description=(
                "> ⭑₊˚꒰🏹꒱﹕**Você decide o formato que vai sacar**\n\n"
                f"> ⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, escolha a modalidade do seu saque. Este é o formato do saque simples — seu dado base é **5** e sobe **+1** a cada nível.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 📌﹕ **Modalidades de Saque**\n\n"
                "> ꒰2️⃣ ꒱ - **2v2:** Saque na modalidade onde tem 2 pessoas em cada lado da quadra.\n\n"
                "> ꒰3️⃣ ꒱ - **3v3:** Saque na modalidade onde tem 3 pessoas em cada lado da quadra.\n\n"
                "> ꒰4️⃣ ꒱ - **4v4:** Saque na modalidade onde tem 4 pessoas em cada lado da quadra.\n\n"
                "> ꒰6️⃣ ꒱ - **6v6:** Saque na modalidade onde tem 6 pessoas em cada lado da quadra.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 🎲﹕ **Tempo de Reação**\n\n"
                "> ꒰💬꒱ - **Atenção:** O cronômetro está rodando. Se a escolha não for feita em 10 segundos, a bola cai — e o ponto é do adversário.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
            ),
            color=discord.Color.blue() # A cor azul bebê que você pediu
        )
        
        # A nova imagem do Sugawara
        embed_modalidade.set_image(url="https://i.postimg.cc/GhPfZjyx/sugawara.jpg")
        
        # O bot edita a mensagem original, mudando o texto, a imagem e os botões
        await interaction.response.edit_message(embed=embed_modalidade, view=BotoesModalidade())

    @discord.ui.button(label="Complexo", emoji="🤓", style=discord.ButtonStyle.danger)
    async def botao_complexo(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu o **Saque Complexo**! (Ação a ser implementada)", ephemeral=True)


# --- O COMANDO INICIAL (d!s) ---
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

async def setup(bot):
    await bot.add_cog(Saque(bot))