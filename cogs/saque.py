import discord
from discord.ext import commands

# Dicionário com as imagens das quadras para cada modalidade
IMAGENS_QUADRA = {
    "2v2": "https://i.postimg.cc/HWrdDFYV/Screenshot-2026-11-28-at-18-22-17.png",
    "3v3": "https://i.postimg.cc/9QGkHYwt/Screenshot-2026-11-28-at-18-20-56.png",
    "4v4": "https://i.postimg.cc/hj3y1C6N/Screenshot-2026-11-28-at-18-21-40.png",
    "6v6": "https://i.postimg.cc/523ZFm4D/Screenshot-2026-11-28-at-18-24-31.png"
}

# --- TELA 3: BOTÕES DE POSIÇÃO (1, 2, 3, 4, 5, 6) ---
class BotoesPosicao(discord.ui.View):
    def __init__(self, modalidade):
        super().__init__(timeout=15.0)
        self.modalidade = modalidade
        
        # Aqui decidimos quais posições existem em cada modalidade
        if modalidade == "2v2":
            posicoes = [1, 2]
        elif modalidade == "3v3":
            posicoes = [1, 2, 3]
        elif modalidade == "4v4":
            posicoes = [1, 2, 3, 4]
        else: # 6v6
            posicoes = [1, 2, 3, 4, 5, 6]

        # Criamos os botões dinamicamente baseados nas posições
        emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣"}
        
        for pos in posicoes:
            botao = discord.ui.Button(
                label=f"Posição {pos}", 
                emoji=emojis[pos], 
                style=discord.ButtonStyle.secondary,
                custom_id=f"pos_{pos}"
            )
            botao.callback = self.criar_callback(pos)
            self.add_item(botao)

    def criar_callback(self, posicao):
        async def callback(interaction: discord.Interaction):
            # Aqui será a lógica final de rolar o dado, mirar, etc.
            await interaction.response.send_message(f"Você mirou na **Posição {posicao}** na modalidade **{self.modalidade}**! (Rolagem de dado a ser implementada)", ephemeral=True)
        return callback


# --- TELA 2: BOTÕES DE MIRA (Sem mira, Parcial, Certeira) ---
class BotoesMira(discord.ui.View):
    def __init__(self, modalidade):
        super().__init__(timeout=15.0)
        self.modalidade = modalidade

    @discord.ui.button(label="Sem mira", emoji="❌", style=discord.ButtonStyle.secondary)
    async def botao_sem_mira(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f"Você escolheu **Sem Mira** na modalidade **{self.modalidade}**! A bola vai pra qualquer lugar. (Lógica a ser implementada)", ephemeral=True)

    @discord.ui.button(label="Mira Parcial", emoji="🟡", style=discord.ButtonStyle.primary)
    async def botao_mira_parcial(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Texto e imagem da tela de posições
        embed_posicao = discord.Embed(
            description=(
                "> ⭑₊˚꒰🏹꒱﹕**Você iniciou a preparação para um saque de nível [X]!**\n\n"
                f"> ⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque clicando em uma das opções abaixo. Você tem 15 segundos para decidir! Como este é um saque básico, a base do rolamento começa em 5 e sobe +1 a cada nível. Quanto mais você tenta mirar, maior a chance de enviar a bola para fora.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 📌﹕ **Mira do Saque**\n\n"
                "> ꒰1️⃣ ꒱ - **Posição 1:** Fundo direito, quem estiver no saque.\n"
                "> ꒰2️⃣ ꒱ - **Posição 2:** Frente direita, área de ataque.\n"
                "> ꒰3️⃣ ꒱ - **Posição 3:** Frente central, o meio da rede onde a defesa esta montada.\n"
                "> ꒰4️⃣ ꒱ - **Posição 4:** Frente esquerda, onde pode tanto haver defesa ou ataque.\n"
                "> ꒰5️⃣ ꒱ - **Posição 5:** Fundo esquerdo, onde a recepção normalmente se posiciona.\n"
                "> ꒰6️⃣ ꒱ - **Posição 6:** Fundo central, onde pode haver qualquer coisa.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - **Observação:** O tempo está passando. Se você não escolher a mira em até 15 segundos, a jogada é cancelada e o ponto vai direto para o time adversário."
            ),
            color=discord.Color.blue()
        )
        embed_posicao.set_image(url=IMAGENS_QUADRA[self.modalidade])
        
        # Envia a tela de posições
        await interaction.response.edit_message(embed=embed_posicao, view=BotoesPosicao(self.modalidade))

    @discord.ui.button(label="Mira Certeira", emoji="🎯", style=discord.ButtonStyle.danger)
    async def botao_mira_certeira(self, interaction: discord.Interaction, button: discord.ui.Button):
        # A lógica é a mesma da Parcial (abre a tela de posições)
        embed_posicao = discord.Embed(
            description=(
                "> ⭑₊˚꒰🏹꒱﹕**Você iniciou a preparação para um saque de nível [X]!**\n\n"
                f"> ⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque clicando em uma das opções abaixo. Você tem 15 segundos para decidir! Como este é um saque básico, a base do rolamento começa em 5 e sobe +1 a cada nível. Quanto mais você tenta mirar, maior a chance de enviar a bola para fora.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 📌﹕ **Mira do Saque**\n\n"
                "> ꒰1️⃣ ꒱ - **Posição 1:** Fundo direito, quem estiver no saque.\n"
                "> ꒰2️⃣ ꒱ - **Posição 2:** Frente direita, área de ataque.\n"
                "> ꒰3️⃣ ꒱ - **Posição 3:** Frente central, o meio da rede onde a defesa esta montada.\n"
                "> ꒰4️⃣ ꒱ - **Posição 4:** Frente esquerda, onde pode tanto haver defesa ou ataque.\n"
                "> ꒰5️⃣ ꒱ - **Posição 5:** Fundo esquerdo, onde a recepção normalmente se posiciona.\n"
                "> ꒰6️⃣ ꒱ - **Posição 6:** Fundo central, onde pode haver qualquer coisa.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - **Observação:** O tempo está passando. Se você não escolher a mira em até 15 segundos, a jogada é cancelada e o ponto vai direto para o time adversário."
            ),
            color=discord.Color.blue()
        )
        embed_posicao.set_image(url=IMAGENS_QUADRA[self.modalidade])
        
        await interaction.response.edit_message(embed=embed_posicao, view=BotoesPosicao(self.modalidade))


# --- TELA 1: BOTÕES DE MODALIDADE (2v2, 3v3, etc) ---
class BotoesModalidade(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)

    @discord.ui.button(label="2v2", emoji="2️⃣", style=discord.ButtonStyle.primary)
    async def botao_2v2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_mira(interaction, "2v2")

    @discord.ui.button(label="3v3", emoji="3️⃣", style=discord.ButtonStyle.primary)
    async def botao_3v3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_mira(interaction, "3v3")

    @discord.ui.button(label="4v4", emoji="4️⃣", style=discord.ButtonStyle.primary)
    async def botao_4v4(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_mira(interaction, "4v4")

    @discord.ui.button(label="6v6", emoji="6️⃣", style=discord.ButtonStyle.primary)
    async def botao_6v6(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_mira(interaction, "6v6")

    async def ir_para_mira(self, interaction: discord.Interaction, modalidade):
        embed_mira = discord.Embed(
            description=(
                "> ⭑₊˚꒰🏹꒱﹕**Você iniciou a preparação para um saque de nível [X]!**\n\n"
                f"> ⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque clicando em uma das opções abaixo. Você tem 15 segundos para decidir! Como este é um saque básico, a base do rolamento começa em 5 e sobe +1 a cada nível. Quanto mais você tenta mirar, maior a chance de enviar a bola para fora.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 📌﹕ **Mira do Saque**\n\n"
                "> ꒰❌꒱ - **Sem mira:** A bola é enviada sem direção definida. Qualquer jogador do time adversário tem a mesma probabilidade de receber.\n\n"
                "> ꒰🟡꒱ - **Mira uma região:** Você foca em um setor específico da quadra. A bola tem grande chance de cair na área escolhida e nos arredores.\n\n"
                "> ꒰🎯꒱ - **Mira certeira:** Você aponta para um jogador específico. A bola vai na direção dele.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "> ⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - **Observação:** O tempo está passando. Se você não escolher a mira em até 15 segundos, a jogada é cancelada e o ponto vai direto para o time adversário."
            ),
            color=discord.Color.blue()
        )
        embed_mira.set_image(url=IMAGENS_QUADRA[modalidade])
        
        await interaction.response.edit_message(embed=embed_mira, view=BotoesMira(modalidade))


# --- TELA 0: BOTÕES DE SIMPLES E COMPLEXO (O comando principal) ---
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
            color=discord.Color.blue()
        )
        embed_modalidade.set_image(url="https://i.postimg.cc/GhPfZjyx/sugawara.jpg")
        await interaction.response.edit_message(embed=embed_modalidade, view=BotoesModalidade())

    @discord.ui.button(label="Complexo", emoji="🤓", style=discord.ButtonStyle.danger)
    async def botao_complexo(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Você escolheu o **Saque Complexo**! (Ação a ser implementada)", ephemeral=True)


# --- COMANDO INICIAL ---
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