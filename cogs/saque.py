import discord
from discord.ext import commands
import random
import asyncio
from cogs.levantamento import RALLY_ATIVO  # Importa o controle de estado

# --- IMAGENS DAS QUADRAS INICIAIS ---
IMAGENS_QUADRA = {
    "2v2": "https://i.postimg.cc/HWrdDFYV/Screenshot-2026-11-28-at-18-22-17.png",
    "3v3": "https://i.postimg.cc/9QGkHYwt/Screenshot-2026-11-28-at-18-20-56.png",
    "4v4": "https://i.postimg.cc/hj3y1C6N/Screenshot-2026-11-28-at-18-21-40.png",
    "6v6": "https://i.postimg.cc/523ZFm4D/Screenshot-2026-11-28-at-18-24-31.png"
}

# --- IMAGENS DO RESULTADO DO SAQUE ---
def obter_imagem_resultado(modalidade, posicao):
    if posicao == 1:
        if modalidade in ["2v2", "3v3", "6v6"]:
            return "https://i.postimg.cc/zB0ZZSM6/Screenshot-2026-11-28-at-18-18-16.png"
        else:
            return "https://i.postimg.cc/636g043f/Screenshot-2026-11-28-at-18-19-25.png"
    elif posicao == 2:
        if modalidade in ["2v2"]:
            return "https://i.postimg.cc/bv94k9q6/Screenshot-2026-11-28-at-18-19-00.png"
        else:
            return "https://i.postimg.cc/J02ft7Rs/Screenshot-2026-11-28-at-18-18-26.png"
    elif posicao == 3:
        if modalidade in ["6v6"]:
            return "https://i.postimg.cc/bv94k9q6/Screenshot-2026-11-28-at-18-19-00.png"
        else:
            return "https://i.postimg.cc/wTtKZNkr/Screenshot-2026-11-28-at-18-18-39.png"
    elif posicao == 4:
        if modalidade in ["4v4"]:
            return "https://i.postimg.cc/Pxf94vxX/Screenshot-2026-11-28-at-18-19-15.png"
        else:
            return "https://i.postimg.cc/wTtKZNkr/Screenshot-2026-11-28-at-18-18-39.png"
    elif posicao == 5:
        return "https://i.postimg.cc/Pxf94vxX/Screenshot-2026-11-28-at-18-19-15.png"
    elif posicao == 6:
        return "https://i.postimg.cc/zB0ZZSM6/Screenshot-2026-11-28-at-18-18-16.png"
    return "https://i.postimg.cc/Xq6qczD9/a.gif"

def calcular_saque(nivel, mira_tipo, posicao_escolhida=None):
    base = 5 + nivel - 1 
    buffs = 0
    dado_puro = random.randint(1, base)
    valor_final = dado_puro + buffs
    
    if mira_tipo == "sem_mira": alvo = 2
    elif mira_tipo == "parcial": alvo = 6
    else: alvo = 7

    if mira_tipo == "sem_mira": acertou_mira = True 
    elif mira_tipo == "parcial": acertou_mira = random.random() <= 0.50 
    else: acertou_mira = True if valor_final >= alvo else False 

    diferenca = valor_final - alvo
    
    if valor_final < alvo:
        qualidade = "fora" 
        cor = discord.Color.dark_theme() 
    elif diferenca <= 1:
        qualidade = "ruim"
        cor = discord.Color.dark_red()
    elif diferenca <= 4:
        qualidade = "normal"
        cor = discord.Color.light_grey()
    elif diferenca <= 8:
        qualidade = "boa"
        cor = discord.Color.green()
    else:
        qualidade = "perfeito"
        cor = discord.Color.gold()
        
    return dado_puro, buffs, base, valor_final, qualidade, cor, acertou_mira

def gerar_texto_posicoes(modalidade):
    descricoes = {
        1: "Fundo direito, quem estiver no saque.",
        2: "Frente direita, área de ataque.",
        3: "Frente central, o meio da rede onde a defesa esta montada.",
        4: "Frente esquerda, onde pode tanto haver defesa ou ataque.",
        5: "Fundo esquerdo, onde a recepção normalmente se posiciona.",
        6: "Fundo central, onde pode haver qualquer coisa."
    }
    if modalidade == "2v2": posicoes = [1, 2]
    elif modalidade == "3v3": posicoes = [1, 2, 3]
    elif modalidade == "4v4": posicoes = [1, 2, 3, 4]
    else: posicoes = [1, 2, 3, 4, 5, 6]
    
    texto = ""
    for pos in posicoes:
        texto += f"꒰{pos}️⃣ ꒱ - **Posição {pos}:** {descricoes[pos]}\n"
    return texto

class BotoesPosicao(discord.ui.View):
    def __init__(self, modalidade, mira_tipo):
        super().__init__(timeout=15.0)
        self.modalidade = modalidade
        self.mira_tipo = mira_tipo
        
        if modalidade == "2v2": posicoes = [1, 2]
        elif modalidade == "3v3": posicoes = [1, 2, 3]
        elif modalidade == "4v4": posicoes = [1, 2, 3, 4]
        else: posicoes = [1, 2, 3, 4, 5, 6]

        emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣"}
        
        for pos in posicoes:
            botao = discord.ui.Button(emoji=emojis[pos], style=discord.ButtonStyle.secondary, custom_id=f"pos_{pos}")
            botao.callback = self.criar_callback(pos)
            self.add_item(botao)

    def criar_callback(self, posicao):
        async def callback(interaction: discord.Interaction):
            await self.executar_saque(interaction, posicao)
        return callback

    async def executar_saque(self, interaction, posicao):
        nivel = 1 
        dado_puro, buffs, base, valor_final, qualidade, cor, acertou_mira = calcular_saque(nivel, self.mira_tipo, posicao)
        
        if self.mira_tipo == "sem_mira": texto_mira = "sem mirar em um alvo específico"
        else: texto_mira = f"mirando na Posição {posicao}"

        if qualidade == "fora":
            embed_isolado = discord.Embed(
                title=f"⭑₊˚꒰🎯꒱﹕ Você executou um saque de nível {nivel}!",
                description=(
                    f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você {texto_mira}. A sua tentativa de saque foi **isolada**. A bola foi para FORA!\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                    f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
                    f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buffs}\n"
                    f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d{base}+{buffs}\n"
                    f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final}\n"
                    f"> ꒰ 💬 ꒱ - __``Observação:``__ Ponto direto do adversario"
                ),
                color=cor
            )
            embed_isolado.set_image(url="https://i.postimg.cc/tJxbJ2Dx/HYCTZ4v7r-Z3d-P-enhanced.gif")
            await interaction.response.edit_message(embed=embed_isolado, view=None)
            return

        if qualidade == "ruim": texto_reacao = "pelo visto você ta precisando treinar mais!"
        elif qualidade == "normal": texto_reacao = "não foi perfeito, mas deu pra colocar a bola em jogo."
        elif qualidade == "boa": texto_reacao = "Um saque forte! A recepção vai ter que se esforçar."
        else: texto_reacao = "UM SAQUE PERFEITO! A bola desce como um foguete."

        embed = discord.Embed(
            title=f"⭑₊˚꒰🎯꒱﹕ Você executou um saque de nível {nivel}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você {texto_mira}. A sua tentativa de saque foi **{qualidade}**. {texto_reacao}\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
                f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buffs}\n"
                f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d{base}+{buffs}\n"
                f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final}\n"
                f"> ꒰ 💬 ꒱ - __``Observação:``__ A recepção tem 20 segundos para reagir."
            ),
            color=cor
        )
        embed.set_image(url="https://i.postimg.cc/Xq6qczD9/a.gif")
        await interaction.response.edit_message(embed=embed, view=None)

        if self.mira_tipo == "sem_mira":
            pos_validas = {"2v2": [1,2], "3v3": [1,2,3], "4v4": [1,2,3,4], "6v6": [1,2,3,4,5,6]}
            pos_final = random.choice(pos_validas[self.modalidade])
            texto_posicao = f"O saque foi para a posição {pos_final}!"
        elif self.mira_tipo == "parcial" and not acertou_mira:
            pos_final = posicao + 1 if posicao < 6 else posicao - 1
            qualidade = "ruim" 
            cor = discord.Color.dark_red()
            texto_posicao = f"O saque foi para a posição {pos_final}!"
        else:
            texto_posicao = f"O saque foi para a posição {posicao}!"
            pos_final = posicao
        
        imagem_resultado = obter_imagem_resultado(self.modalidade, pos_final)

        embed_aviso = discord.Embed(
            title=f"⭑₊˚꒰🏹꒱﹕ {texto_posicao}",
            description=(
                f"⭑₊˚𖦹﹕ㅤReajam ao saque o quanto antes, ou, até ``20 segundos``! O comando é ``d!r-s``, saque da qualidade {qualidade}.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                "> ꒰ 💬 ꒱ - __``Observação:``__ Alguém reaja em até ``20 segundos``!"
            ),
            color=cor
        )
        embed_aviso.set_image(url=imagem_resultado)
        await interaction.channel.send(embed=embed_aviso)

        # --- TIMER DO NO TOUCH ACE ---
        RALLY_ATIVO.clear() # Limpa qualquer rally anterior
        await asyncio.sleep(20)
        
        # Se ninguém tiver ativado a recepção (RALLY_ATIVO vazio), é Ace
        if not RALLY_ATIVO:
            embed_ace = discord.Embed(
                title="⭑₊˚꒰ 🎯  ꒱﹕ No touch ace!",
                description=(
                    "⭑₊˚𖦹﹕ㅤParece que ninguém teve tempo de reação para receber esse saque e ele passou direto marcando um ponto grátis para a equipe que sacou! ``20 Segundos`` é muito tempo para apenas apreciar a vista, vamo querer por a cabeça de volta no jogo?\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "> ꒰💬꒱ - __``Observação:``__ Parece que ninguém recebeu, ponto direto do time que sacou!"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            embed_ace.set_image(url="https://i.postimg.cc/c4V0MYSk/ezgif-com-video-to-gif-converter-(5).gif")
            await interaction.channel.send(embed=embed_ace)


class BotoesMira(discord.ui.View):
    def __init__(self, modalidade):
        super().__init__(timeout=15.0)
        self.modalidade = modalidade

    @discord.ui.button(label="Sem mira", emoji="❌", style=discord.ButtonStyle.secondary)
    async def botao_sem_mira(self, interaction: discord.Interaction, button: discord.ui.Button):
        view_pos = BotoesPosicao(self.modalidade, "sem_mira")
        await view_pos.executar_saque(interaction, None)

    @discord.ui.button(label="Mira Parcial", emoji="🟡", style=discord.ButtonStyle.primary)
    async def botao_mira_parcial(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.mostrar_posicoes(interaction, "parcial")

    @discord.ui.button(label="Mira Certeira", emoji="🎯", style=discord.ButtonStyle.danger)
    async def botao_mira_certeira(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.mostrar_posicoes(interaction, "certeira")

    async def mostrar_posicoes(self, interaction, mira_tipo):
        texto_posicoes = gerar_texto_posicoes(self.modalidade)
        embed_posicao = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você iniciou a preparação para um saque!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Mira do Saque**__\n\n"
                f"{texto_posicoes}\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a mira em até 15 segundos!"
            ),
            color=discord.Color.blue()
        )
        embed_posicao.set_image(url=IMAGENS_QUADRA[self.modalidade])
        await interaction.response.edit_message(embed=embed_posicao, view=BotoesPosicao(self.modalidade, mira_tipo))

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

    async def ir_para_mira(self, interaction, modalidade):
        embed_mira = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você iniciou a preparação para um saque!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Mira do Saque**__\n\n"
                "> ꒰ ❌ ꒱ - __**Sem mira:**__ Bola sem direção definida.\n"
                "> ꒰ 🟡 ꒱ - __**Mira parcial:**__ Foca em um setor específico.\n"
                "> ꒰ 🎯 ꒱ - __**Mira certeira:**__ Aponta para um jogador específico.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a mira em até 15 segundos!"
            ),
            color=discord.Color.blue()
        )
        embed_mira.set_image(url=IMAGENS_QUADRA[modalidade])
        await interaction.response.edit_message(embed=embed_mira, view=BotoesMira(modalidade))

class BotoesSaque(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)

    @discord.ui.button(label="Simples", emoji="🥴", style=discord.ButtonStyle.primary)
    async def botao_simples(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed_modalidade = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você decide o formato que vai sacar",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, escolha a modalidade do seu saque.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Modalidades de Saque**__\n\n"
                "> ꒰ 2️⃣ ꒱ - __**2v2:**__ 2 pessoas em cada lado.\n"
                "> ꒰ 3️⃣ ꒱ - __**3v3:**__ 3 pessoas em cada lado.\n"
                "> ꒰ 4️⃣ ꒱ - __**4v4:**__ 4 pessoas em cada lado.\n"
                "> ꒰ 6️⃣ ꒱ - __**6v6:**__ 6 pessoas em cada lado.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Tempo de Reação**__\n\n"
                "> ꒰ 💬 ꒱ - __``Atenção:``__ Escolha em até 10 segundos!"
            ),
            color=discord.Color.blue()
        )
        embed_modalidade.set_image(url="https://i.postimg.cc/GhPfZjyx/sugawara.jpg")
        await interaction.response.edit_message(embed=embed_modalidade, view=BotoesModalidade())

    @discord.ui.button(label="Complexo", emoji="🤓", style=discord.ButtonStyle.danger)
    async def botao_complexo(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Saque Complexo (Em breve)", ephemeral=True)

class Saque(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="s")
    async def saque(self, ctx):
        # TRAVA: Se já tiver um rally ativo, não pode sacar
        if RALLY_ATIVO:
            await ctx.send("❌ Já existe um rally em andamento! Espere a jogada atual terminar.", ephemeral=True)
            return

        embed = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você se prepara para sacar.",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, a quadra prende a respiração. A escolha é sua: jogar no seguro ou arriscar o saque matador. Você tem 10 segundos para decidir.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Tipos de Saque**__\n\n"
                "> ꒰ 🥴 ꒱ - __**Simples:**__ O arroz com feijão.\n"
                "> ꒰ 🤓 ꒱ - __**Complexo:**__ Requer 8 níveis de Maestria.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Tempo de Reação**__\n\n"
                "> ꒰ 💬 ꒱ - __``Atenção:``__ O cronômetro está rodando!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url="https://i.postimg.cc/2j49Z6yX/hajime-(1).gif")
        await ctx.send(embed=embed, view=BotoesSaque())

async def setup(bot):
    await bot.add_cog(Saque(bot))