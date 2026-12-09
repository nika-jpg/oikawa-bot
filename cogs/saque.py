import discord
from discord.ext import commands
import random, asyncio, estado
from database import obter_jogador
from utils import COR_TIMEOUT, gerenciar_timer

IMAGENS_QUADRA = {
    "2v2": "https://i.postimg.cc/HWrdDFYV/Screenshot-2026-11-28-at-18-22-17.png",
    "3v3": "https://i.postimg.cc/9QGkHYwt/Screenshot-2026-11-28-at-18-20-56.png",
    "4v4": "https://i.postimg.cc/hj3y1C6N/Screenshot-2026-11-28-at-18-21-40.png",
    "6v6": "https://i.postimg.cc/523ZFm4D/Screenshot-2026-11-28-at-18-24-31.png"
}
GIF_TIMEOUT_SAQUE = "https://i.postimg.cc/VkdwPnx6/d-KEd1ga-Dzd0Ud9-ezgif-com-video-to-gif-converter.gif"
GIF_ACE = "https://i.postimg.cc/c4V0MYSk/ezgif-com-video-to-gif-converter-(5).gif"

def obter_imagem_resultado(modalidade, posicao):
    if posicao == 1:
        return "https://i.postimg.cc/zB0ZZSM6/Screenshot-2026-11-28-at-18-18-16.png" if modalidade in ["2v2", "3v3", "6v6"] else "https://i.postimg.cc/636g043f/Screenshot-2026-11-28-at-18-19-25.png"
    elif posicao == 2:
        return "https://i.postimg.cc/bv94k9q6/Screenshot-2026-11-28-at-18-19-00.png" if modalidade == "2v2" else "https://i.postimg.cc/J02ft7Rs/Screenshot-2026-11-28-at-18-18-26.png"
    elif posicao == 3:
        return "https://i.postimg.cc/bv94k9q6/Screenshot-2026-11-28-at-18-19-00.png" if modalidade == "6v6" else "https://i.postimg.cc/wTtKZNkr/Screenshot-2026-11-28-at-18-18-39.png"
    elif posicao == 4:
        return "https://i.postimg.cc/Pxf94vxX/Screenshot-2026-11-28-at-18-19-15.png" if modalidade == "4v4" else "https://i.postimg.cc/wTtKZNkr/Screenshot-2026-11-28-at-18-18-39.png"
    elif posicao == 5:
        return "https://i.postimg.cc/Pxf94vxX/Screenshot-2026-11-28-at-18-19-15.png"
    elif posicao == 6:
        return "https://i.postimg.cc/zB0ZZSM6/Screenshot-2026-11-28-at-18-18-16.png"
    return "https://i.postimg.cc/Xq6qczD9/a.gif"

def calcular_saque(nivel, mira_tipo, maestria_saque=0):
    # CORREÇÃO: Agora o 'nivel' é um número inteiro, não um dicionário.
    base = 10 + nivel 
    buffs = maestria_saque
    dado_puro = random.randint(1, base)
    valor_final = dado_puro + buffs

    alvo = {"sem": 2, "parcial": 6, "certeira": 7}[mira_tipo]
    if mira_tipo == "sem":
        acertou_mira = True
    elif mira_tipo == "parcial":
        acertou_mira = random.random() <= 0.50
    else:
        acertou_mira = valor_final >= alvo

    diferenca = valor_final - alvo
    if valor_final < alvo:
        qualidade, cor = "fora", discord.Color.dark_theme()
    elif diferenca <= 1:
        qualidade, cor = "ruim", discord.Color.dark_red()
    elif diferenca <= 4:
        qualidade, cor = "normal", discord.Color.light_grey()
    elif diferenca <= 8:
        qualidade, cor = "boa", discord.Color.green()
    else:
        qualidade, cor = "perfeita", discord.Color.gold()
    return dado_puro, buffs, base, valor_final, qualidade, cor, acertou_mira

def gerar_texto_posicoes(modalidade):
    descricoes = {1: "Fundo direito, quem estiver no saque.", 2: "Frente direita, área de ataque.", 3: "Frente central, o meio da rede onde a defesa esta montada.", 4: "Frente esquerda, onde pode tanto haver defesa ou ataque.", 5: "Fundo esquerdo, onde a recepção normalmente se posiciona.", 6: "Fundo central, onde pode haver qualquer coisa."}
    posicoes = {"2v2": [1, 2], "3v3": [1, 2, 3], "4v4": [1, 2, 3, 4], "6v6": [1, 2, 3, 4, 5, 6]}[modalidade]
    return "".join(f"꒰{pos}️⃣ ꒱ - Posição {pos}: {descricoes[pos]}\n" for pos in posicoes)

def _embed_timeout_saque():
    return discord.Embed(
        title="⭑₊˚꒰ 🏹 ꒱﹕ Você perdeu o tempo do saque!",
        description=(
            "⭑₊˚𖦹﹕ㅤParece que você pensou tanto no saque que esqueceu que tem tempo para executa-lo! Parece que os ``10 segundos`` que você tinha não eram o suficiente para sacar, pensa mais rápido da próxima vez!\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - **Observação:** Ponto do time adversário"
        ),
        color=COR_TIMEOUT
    ).set_image(url=GIF_TIMEOUT_SAQUE)

async def timer_ace(channel, match, token):
    await asyncio.sleep(20 + 1.5)
    if match.get("saque_token") != token or match["rally"] or match.get("saque_atual") is None:
        return
    match["saque_atual"] = None
    embed = discord.Embed(
        title="⭑₊˚꒰ 🎯 ꒱﹕ No touch ace!",
        description=(
            "⭑₊˚𖦹﹕ㅤNinguém reagiu! A bola passou direto e o ponto é do time que sacou.\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - **Observação:** Ponto direto do saque!"
        ),
        color=discord.Color.from_rgb(0, 0, 0)
    ).set_image(url=GIF_ACE)
    await channel.send(embed=embed)

class BotoesPosicao(discord.ui.View):
    def __init__(self, modalidade, mira_tipo, nivel, maestria_saque):
        super().__init__(timeout=None)
        self.modalidade = modalidade
        self.mira_tipo = mira_tipo
        self.nivel = nivel
        self.maestria_saque = maestria_saque
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

        posicoes = {"2v2": [1, 2], "3v3": [1, 2, 3], "4v4": [1, 2, 3, 4], "6v6": [1, 2, 3, 4, 5, 6]}[modalidade]
        emojis = {1: "1️⃣", 2: "2️⃣", 3: "3️⃣", 4: "4️⃣", 5: "5️⃣", 6: "6️⃣"}
        for pos in posicoes:
            botao = discord.ui.Button(emoji=emojis[pos], style=discord.ButtonStyle.secondary, custom_id=f"pos_{pos}")
            botao.callback = self.criar_callback(pos)
            self.add_item(botao)

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, _embed_timeout_saque(), 15.0)
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done():
            self.task_timer.cancel()
        self.stop()

    def criar_callback(self, posicao):
        async def callback(interaction: discord.Interaction):
            if self._encerrada: return
            self.encerrar()
            await self.executar_saque(interaction, posicao)
        return callback

    async def executar_saque(self, interaction, posicao):
        match = estado.get_match(interaction.channel.id)
        # CORREÇÃO: Passando self.nivel (int) e self.maestria_saque (int)
        dado_puro, buffs, base, valor_final, qualidade, cor, acertou_mira = calcular_saque(self.nivel, self.mira_tipo, self.maestria_saque)
        texto_mira = "sem mirar em um alvo específico" if self.mira_tipo == "sem" else f"mirando na Posição {posicao}"

        if qualidade == "fora":
            embed_isolado = discord.Embed(
                title=f"⭑₊˚꒰🎯꒱﹕ Você executou um saque de nível {self.nivel}!",
                description=(
                    f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você {texto_mira}. A sua tentativa de saque foi isolada. A bola foi para FORA! Você forçou demais a mira e acabou errando a quadra inteira.\n\n"
                    "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                    "⭑₊˚ 🎲﹕ Dados\n\n"
                    f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                    f"꒰ 🌟 ꒱ - Buffs: {buffs}\n"
                    f"꒰ 🎲 ꒱ - Dado tentado: 1d{base}+{buffs}\n"
                    f"꒰ 🍀 ꒱ - Valor final: {valor_final}\n"
                    f"꒰ 💬 ꒱ - Observação: Ponto direto do adversario"
                ),
                color=cor
            )
            embed_isolado.set_image(url="https://i.postimg.cc/tJxbJ2Dx/HYCTZ4v7r-Z3d-P-enhanced.gif")
            await interaction.response.edit_message(embed=embed_isolado, view=None)
            match["saque_atual"] = None
            match["saque_token"] = None
            if match.get("timer_saque"):
                match["timer_saque"].cancel()
                match["timer_saque"] = None
            return

        texto_reacao = {
            "ruim": "pelo visto você ta precisando treinar mais! Nesse caso, o líbero e o ponta podem tentar pegar mesmo que a bola não tenha caído neles!",
            "normal": "não foi perfeito, mas deu pra colocar a bola em jogo. O líbero pode tentar pegar se a bola não cair nele.",
            "boa": "Um saque forte! A recepção vai ter que se esforçar para não deixar cair.",
            "perfeita": "UM SAQUE PERFEITO! A bola desce como um foguete, a recepção vai penar pra pegar isso!"
        }.get(qualidade, "")

        embed = discord.Embed(
            title=f"⭑₊˚꒰🎯꒱﹕ Você executou um saque de nível {self.nivel}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você {texto_mira}. A sua tentativa de saque foi {qualidade}. {texto_reacao}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Dados\n\n"
                f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                f"꒰ 🌟 ꒱ - Buffs: {buffs}\n"
                f"꒰ 🎲 ꒱ - Dado tentado: 1d{base}+{buffs}\n"
                f"꒰ 🍀 ꒱ - Valor final: {valor_final}\n"
                f"꒰ 💬 ꒱ - Observação: A recepção tem 20 segundos para reagir ao saque e recebe-lo"
            ),
            color=cor
        )
        embed.set_image(url="https://i.postimg.cc/Xq6qczD9/a.gif")
        await interaction.response.edit_message(embed=embed, view=None)

        if self.mira_tipo == "sem":
            pos_final = random.choice({"2v2": [1, 2], "3v3": [1, 2, 3], "4v4": [1, 2, 3, 4], "6v6": [1, 2, 3, 4, 5, 6]}[self.modalidade])
            texto_posicao = f"O saque foi para a posição {pos_final}!"
        elif self.mira_tipo == "parcial" and not acertou_mira:
            pos_final = posicao + 1 if posicao < 6 else posicao - 1
            qualidade = "ruim"; cor = discord.Color.dark_red()
            texto_posicao = f"O saque foi para a posição {pos_final}!"
        else:
            texto_posicao = f"O saque foi para a posição {posicao}!"
            pos_final = posicao

        imagem_resultado = obter_imagem_resultado(self.modalidade, pos_final)
        embed_aviso = discord.Embed(
            title=f"⭑₊˚꒰🏹꒱﹕ {texto_posicao}",
            description=(
                f"⭑₊˚𖦹﹕ㅤReajam ao saque o quanto antes, ou, até ``20 segundos``! O comando da recepção de saque é ``d!r-s``, sendo um saque da qualidade {qualidade}, "
                + ("líbero e pontas podem se posicionar para receber o saque mesmo que o saque nao tenha caído na posição deles!" if qualidade == "ruim" else ("apenas o líbero pode tentar pegar o saque se não cair nele!" if qualidade == "normal" else "somente quem estiver na posição do saque pode receber!")) +
                "\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Dados\n\n"
                "꒰ 💬 ꒱ - Observação: Alguém reaja em até ``20 segundos``!"
            ),
            color=cor
        )
        embed_aviso.set_image(url=imagem_resultado)
        await interaction.channel.send(embed=embed_aviso)

        match["rally"] = False
        match["chance_ball"] = False
        match["chance_ball_receber"] = False
        match["saque_atual"] = {"valor": valor_final, "qualidade": qualidade, "posicao": pos_final, "modalidade": self.modalidade, "autor": interaction.user.id}
        token = f"{interaction.user.id}-{asyncio.get_event_loop().time()}"
        match["saque_token"] = token
        if match.get("timer_saque"):
            match["timer_saque"].cancel()
        match["timer_saque"] = asyncio.create_task(timer_ace(interaction.channel, match, token))

class BotoesMira(discord.ui.View):
    def __init__(self, modalidade, nivel, maestria_saque):
        super().__init__(timeout=None)
        self.modalidade = modalidade
        self.nivel = nivel
        self.maestria_saque = maestria_saque
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, _embed_timeout_saque(), 15.0)
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done():
            self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Sem mira", emoji="❌", style=discord.ButtonStyle.secondary)
    async def botao_sem_mira(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        view_pos = BotoesPosicao(self.modalidade, "sem", self.nivel, self.maestria_saque)
        await view_pos.executar_saque(interaction, None)

    @discord.ui.button(label="Mira Parcial", emoji="🟡", style=discord.ButtonStyle.primary)
    async def botao_mira_parcial(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.mostrar_posicoes(interaction, "parcial")

    @discord.ui.button(label="Mira Certeira", emoji="🎯", style=discord.ButtonStyle.danger)
    async def botao_mira_certeira(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.mostrar_posicoes(interaction, "certeira")

    async def mostrar_posicoes(self, interaction, mira_tipo):
        texto_posicoes = gerar_texto_posicoes(self.modalidade)
        embed_posicao = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você iniciou a preparação para um saque!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque clicando em uma das opções abaixo. Você tem 15 segundos para decidir! Como este é um saque básico, a base do rolamento começa em 5 e sobe +1 a cada nível. Quanto mais você tenta mirar, maior a chance de enviar a bola para fora.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 📌﹕ Mira do Saque\n\n"
                f"{texto_posicoes}\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰💬꒱ - Observação: O tempo está passando. Se você não escolher a mira em até 15 segundos, a jogada é cancelada e o ponto vai direto para o time adversário."
            ),
            color=discord.Color.blue()
        )
        embed_posicao.set_image(url=IMAGENS_QUADRA[self.modalidade])
        view_pos = BotoesPosicao(self.modalidade, mira_tipo, self.nivel, self.maestria_saque)
        await interaction.response.edit_message(embed=embed_posicao, view=view_pos)
        await view_pos.iniciar(interaction.message)

class BotoesModalidade(discord.ui.View):
    def __init__(self, nivel, maestria_saque):
        super().__init__(timeout=None)
        self.nivel = nivel
        self.maestria_saque = maestria_saque
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, _embed_timeout_saque(), 10.0)
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done():
            self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="2v2", emoji="2️⃣", style=discord.ButtonStyle.primary)
    async def botao_2v2(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.ir_para_mira(interaction, "2v2")

    @discord.ui.button(label="3v3", emoji="3️⃣", style=discord.ButtonStyle.primary)
    async def botao_3v3(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.ir_para_mira(interaction, "3v3")

    @discord.ui.button(label="4v4", emoji="4️⃣", style=discord.ButtonStyle.primary)
    async def botao_4v4(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.ir_para_mira(interaction, "4v4")

    @discord.ui.button(label="6v6", emoji="6️⃣", style=discord.ButtonStyle.primary)
    async def botao_6v6(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.ir_para_mira(interaction, "6v6")

    async def ir_para_mira(self, interaction, modalidade):
        embed_mira = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você iniciou a preparação para um saque!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, defina o alvo do seu saque clicando em uma das opções abaixo. Você tem 15 segundos para decidir! Como este é um saque básico, a base do rolamento começa em 5 e sobe +1 a cada nível. Quanto mais você tenta mirar, maior a chance de enviar a bola para fora.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 📌﹕ Mira do Saque\n\n"
                "꒰ ❌ ꒱ - Sem mira: A bola é enviada sem direção definida. Qualquer jogador do time adversário tem a mesma probabilidade de receber.\n"
                "꒰ 🟡 ꒱ - Mira uma região: Você foca em um setor específico da quadra. A bola tem grande chance de cair na área escolhida e nos arredores.\n"
                "꒰ 🎯 ꒱ - Mira certeira: Você aponta para um jogador específico. A bola vai na direção dele.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰💬꒱ - Observação: O tempo está passando. Se você não escolher a mira em até 15 segundos, a jogada é cancelada e o ponto vai direto para o time adversário."
            ),
            color=discord.Color.blue()
        )
        embed_mira.set_image(url=IMAGENS_QUADRA[modalidade])
        view_mira = BotoesMira(modalidade, self.nivel, self.maestria_saque)
        await interaction.response.edit_message(embed=embed_mira, view=view_mira)
        await view_mira.iniciar(interaction.message)

class BotoesSaque(discord.ui.View):
    def __init__(self, nivel, maestria_saque):
        super().__init__(timeout=None)
        self.nivel = nivel
        self.maestria_saque = maestria_saque
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, _embed_timeout_saque(), 10.0)
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done():
            self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Simples", emoji="🥴", style=discord.ButtonStyle.primary)
    async def botao_simples(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        embed_modalidade = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você decide o formato que vai sacar",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, escolha a modalidade do seu saque. Este é o formato do saque simples — seu dado base é 5 e sobe +1 a cada nível.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 📌﹕ Modalidades de Saque\n\n"
                "꒰ 2️⃣ ꒱ - 2v2: Saque na modalidade onde tem 2 pessoas em cada lado da quadra.\n"
                "꒰ 3️⃣ ꒱ - 3v3: Saque na modalidade onde tem 3 pessoas em cada lado da quadra.\n"
                "꒰ 4️⃣ ꒱ - 4v4: Saque na modalidade onde tem 4 pessoas em cada lado da quadra.\n"
                "꒰ 6️⃣ ꒱ - 6v6: Saque na modalidade onde tem 6 pessoas em cada lado da quadra.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Tempo de Reação\n\n"
                "꒰ 💬 ꒱ - Atenção: O cronômetro está rodando. Se a escolha não for feita em 10 segundos, a bola cai — e o ponto é do adversário."
            ),
            color=discord.Color.blue()
        )
        embed_modalidade.set_image(url="https://i.postimg.cc/GhPfZjyx/sugawara.jpg")
        view_mod = BotoesModalidade(self.nivel, self.maestria_saque)
        await interaction.response.edit_message(embed=embed_modalidade, view=view_mod)
        await view_mod.iniciar(interaction.message)

    @discord.ui.button(label="Complexo", emoji="🤓", style=discord.ButtonStyle.danger)
    async def botao_complexo(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("Saque Complexo (Em breve)", ephemeral=True)

class Saque(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="s", aliases=["saque", "serve"], case_insensitive=True)
    async def saque(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if match["rally"] or match["chance_ball"] or match["chance_ball_receber"] or match.get("saque_atual"):
            await ctx.send("❌ Já existe uma jogada em andamento neste canal!", delete_after=5)
            return

        jogador = obter_jogador(ctx.author.id)
        
        # CORREÇÃO AQUI: Extraindo o nivel do dicionário
        dados_saque = jogador.get("maestria_saque", {"nivel": 0, "exp": 0})
        nivel = dados_saque["nivel"]
        maestria_saque = dados_saque["nivel"] # Simulando maestria igual ao nivel pra facilitar
        
        embed = discord.Embed(
            title="⭑₊˚꒰🏹꒱﹕ Você se prepara para sacar.",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, a quadra prende a respiração. A bola está na sua mão e o saque define o ritmo do rally. A escolha é sua: jogar no seguro ou arriscar o saque matador. Lembre-se, as técnicas complexas exigem domínio prévio. Você tem 10 segundos para decidir.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 📌﹕ Tipos de Saque\n\n"
                "꒰ 🥴 ꒱ - Simples: O arroz com feijão. Sem efeitos, sem curvas, só a bola cruzando a rede. Se você tiver proficiência alta, ainda dá para mirar em um canto especifico da quadra, fazendo pressão no time adversário e tentando dessincronizar o ataque adversário.\n"
                "꒰ 🤓 ꒱ - Complexo: O saque que quebra padrões. Flutuante, viagem, jornada ou híbrido — todos caem aqui. Para escolher esta opção, você precisa ter a técnica aprendida e 8 níveis de Maestria no fundamento.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Tempo de Reação\n\n"
                "꒰ 💬 ꒱ - Atenção: O cronômetro está rodando. Se a escolha não for feita em 10 segundos, a bola cai e o ponto vai direto pro time adversário."
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url="https://i.postimg.cc/2j49Z6yX/hajime-(1).gif")
        view = BotoesSaque(nivel, maestria_saque)
        message = await ctx.send(embed=embed, view=view)
        await view.iniciar(message)

async def setup(bot):
    await bot.add_cog(Saque(bot))