import discord
from discord.ext import commands
import random
import time
from database import obter_jogador
import estado

IMAGENS_LEV = {
    "third": {"ruim": "https://i.postimg.cc/fRH0PLTv/ezgif-com-video-to-gif-converter-(11).gif", "normal": "https://i.postimg.cc/fRH0PLTv/ezgif-com-video-to-gif-converter-(11).gif", "boa": "https://i.postimg.cc/vZGNzPc1/YTSave-to-You-Tube-Media-Ph-BMYSOBG9E-Karasuno-vs-Aoba-Johsai-Final-Haikyu-001-1080p3-ezgif-com-vide.gif", "perfeita": "https://i.postimg.cc/KzXL785W/YTSave-to-You-Tube-Media-w-OB7Bp-Gb-FT4-Oikawa-Tooru-Best-Plays-001-720p1-ezgif-com-video-to-gif-con.gif"},
    "second": {"ruim": "https://i.postimg.cc/J7bXCXNp/lev-ezgif-com-video-to-gif-converter.gif", "normal": "https://i.postimg.cc/SsbTnD0P/ezgif-com-video-to-gif-converter-(12).gif", "boa": "https://i.postimg.cc/W47j89mF/ezgif-com-video-to-gif-converter-(14).gif", "perfeita": "https://i.postimg.cc/mZ9462Sx/ezgif-com-video-to-gif-converter-(15).gif"},
    "first": {"ruim": "https://i.postimg.cc/hP3HSksL/ezgif-com-video-to-gif-converter-(16).gif", "normal": "https://i.postimg.cc/hP3HSksL/ezgif-com-video-to-gif-converter-(16).gif", "boa": "https://i.postimg.cc/hGDNDKmH/YTSave-to-You-Tube-Media-40G-AYF0d6o-The-Ultimate-SHOWDOWN-Karasuno-vs-Nekoma-highlights-haikyuu-ani.gif", "perfeita": "https://i.postimg.cc/pTQjqBmc/YTSave-to-You-Tube-Media-Ph-BMYSOBG9E-Karasuno-vs-Aoba-Johsai-Final-Haikyu-001-1080p2-ezgif-com-gif.gif"},
    "high": {"ruim": "https://i.postimg.cc/KjLrdsZr/giphy-(2).gif", "normal": "https://i.postimg.cc/TwBJNXXh/giphy-(3).gif", "boa": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif", "perfeita": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"},
    "minus": {"ruim": "https://i.postimg.cc/1X6cLY9d/giphy-(1).gif", "normal": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif", "boa": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif", "perfeita": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"}
}

IMAGENS_PAINEIS = {
    "tecnica": "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExcHFkNTl4NHYxZjJubzlvOW5nYmI1OHF4OHczaW1wbWxnejRwOHF2bSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/KY2bvpCeeidj7rU9FT/giphy.gif",
    "arco": "https://i.postimg.cc/BQ5qqbDZ/ezgif-com-video-to-gif-converter-(7).gif",
    "forca": "https://i.postimg.cc/g2QGYT4d/ezgif-com-video-to-gif-converter-(8).gif",
    "zona": "https://i.postimg.cc/wvJrhWh1/ezgif-com-video-to-gif-converter-(9).gif",
    "profundidade": "https://i.postimg.cc/G3W0TRrm/ezgif-com-video-to-gif-converter-(6).gif",
    "ritmo": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"
}

COMBINACOES = {
    "rasa_explosiva": {"nome": "Minus", "janela_ideal": 2.0, "tempo_reacao": "2s", "tem_apressada": False},
    "baixa_explosiva": {"nome": "Minus", "janela_ideal": 2.0, "tempo_reacao": "2s", "tem_apressada": False},
    "rasa_rapida": {"nome": "Minus", "janela_ideal": 2.0, "tempo_reacao": "2s", "tem_apressada": False},
    "baixa_rapida": {"nome": "First", "janela_ideal": 10.0, "tempo_reacao": "10s", "tem_apressada": False},
    "rasa_firme": {"nome": "First", "janela_ideal": 10.0, "tempo_reacao": "10s", "tem_apressada": False},
    "media_explosiva": {"nome": "First", "janela_ideal": 10.0, "tempo_reacao": "10s", "tem_apressada": False},
    "media_firme": {"nome": "Second", "janela_ideal": 15.0, "tempo_reacao": "15s", "tem_apressada": True},
    "baixa_firme": {"nome": "Second", "janela_ideal": 15.0, "tempo_reacao": "15s", "tem_apressada": True},
    "media_rapida": {"nome": "Second", "janela_ideal": 15.0, "tempo_reacao": "15s", "tem_apressada": True},
    "alta_firme": {"nome": "Third", "janela_ideal": 20.0, "tempo_reacao": "20s", "tem_apressada": True},
    "media_suave": {"nome": "Third", "janela_ideal": 20.0, "tempo_reacao": "20s", "tem_apressada": True},
    "baixa_suave": {"nome": "Third", "janela_ideal": 20.0, "tempo_reacao": "20s", "tem_apressada": True},
    "alta_rapida": {"nome": "High", "janela_ideal": 5.0, "tempo_reacao": "5s", "tem_apressada": False},
    "alta_explosiva": {"nome": "High", "janela_ideal": 5.0, "tempo_reacao": "5s", "tem_apressada": False},
    "alta_suave": {"nome": "High", "janela_ideal": 5.0, "tempo_reacao": "5s", "tem_apressada": False},
}

COR_TIMEOUT = discord.Color.from_rgb(30, 30, 30)


def _embed_timeout_levantamento():
    return discord.Embed(
        title="⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!",
        description=(
            "⭑₊˚𖦹﹕ㅤAcho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente.\n\n"
            "꒰ 💬 ꒱ - Observação: Ponto do time adversário"
        ),
        color=COR_TIMEOUT
    )


def _cancelar_timer_levantamento(match):
    if match.get("timer_levantamento"):
        match["timer_levantamento"].cancel()
        match["timer_levantamento"] = None
    match["levantamento_token"] = None


def _marcar_ponto_adversario(match):
    match["rally"] = False
    match["chance_ball"] = False
    match["chance_ball_receber"] = False
    match["saque_atual"] = None
    match["buffs_cb"] = {"levantador": 0, "cortador": 0}


# ---------- PAINEIS ----------

class PainelTecnica(discord.ui.View):
    def __init__(self, channel_id, autor_id):
        super().__init__(timeout=10.0)
        self.channel_id = channel_id
        self.autor_id = autor_id
        self.mensagem_original = None
        self._finalizado = False

    @discord.ui.button(label="Manchete", emoji="👊", style=discord.ButtonStyle.primary)
    async def botao_manchete(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado:
            return
        self._finalizado = True
        self.stop()
        await self.ir_para_arco(interaction, "manchete")

    @discord.ui.button(label="Toque", emoji="🙌", style=discord.ButtonStyle.secondary)
    async def botao_toque(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado:
            return
        self._finalizado = True
        self.stop()
        await self.ir_para_arco(interaction, "toque")

    @discord.ui.button(label="Com salto", emoji="🤾‍♂️", style=discord.ButtonStyle.danger)
    async def botao_salto(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado:
            return
        self._finalizado = True
        self.stop()
        await self.ir_para_arco(interaction, "salto")

    async def ir_para_arco(self, interaction, tecnica):
        _cancelar_timer_levantamento(estado.get_match(self.channel_id))
        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, A sua técnica já foi escolhida, mas, com qual altura de arco você pretende aplicar na bola? Você tem apenas ``10 segundos`` para definir a escolha da altura de arco!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ 📉 ꒱ - Rasa: Um arco quase que reto, com ganho vertical quase nulo. Normalmente utilizado para levantamentos rápidos para dificultar a vida do bloqueio.\n"
                "꒰ 〰️ ꒱ - Baixa: Uma subida curta e direta, mantendo a essência da bola rápida mesmo ganhando um pouco mais de vertical.\n"
                "꒰ ⤴️ ꒱ - Média: Um arco no meio-termo, onde a bola viaja por uma trajetória mediana e equilibrada, dando mais controle ao atacante.\n"
                "꒰ 🌤️ ꒱ - Alta: Você manda a bola totalmente para cima que ao olhar todos ficam cegos! Uma bola com uma trajetória totalmente para cima, onde para acertar precisa ter uma boa noção de seus timings.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: O tempo está passando. Se você não escolher o arco do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["arco"])
        view_arco = PainelArco(tecnica, self.channel_id, self.autor_id)
        view_arco.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_arco)

    async def on_timeout(self):
        if self._finalizado or not self.mensagem_original:
            return
        await asyncio.sleep(1.5)
        _marcar_ponto_adversario(estado.get_match(self.channel_id))
        try:
            await self.mensagem_original.edit(embed=_embed_timeout_levantamento(), view=None)
        except Exception:
            pass


class PainelArco(discord.ui.View):
    def __init__(self, tecnica, channel_id, autor_id):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.channel_id = channel_id
        self.autor_id = autor_id
        self.mensagem_original = None
        self._finalizado = False

    @discord.ui.button(label="Rasa", emoji="📉", style=discord.ButtonStyle.secondary)
    async def botao_rasa(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_forca(interaction, "rasa")

    @discord.ui.button(label="Baixa", emoji="〰️", style=discord.ButtonStyle.primary)
    async def botao_baixa(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_forca(interaction, "baixa")

    @discord.ui.button(label="Média", emoji="⤴️", style=discord.ButtonStyle.primary)
    async def botao_media(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_forca(interaction, "media")

    @discord.ui.button(label="Alta", emoji="🌤️", style=discord.ButtonStyle.success)
    async def botao_alta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_forca(interaction, "alta")

    async def ir_para_forca(self, interaction, arco):
        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, Você já consegue imaginar a trajetória da bola, mas como você irá soltar essa bola? Você tem apenas ``10 segundos`` para escolher a força do seu toque!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ 🍃 ꒱ - Suave: Um toque feito com carinho e cuidado; a bola sai das suas mãos suavemente, com um carinho que deixa os outros com inveja.\n"
                "꒰ 🛡️ ꒱ - Firme: Um toque firme e concreto, onde a força se encontra na dose exata e não fica maluca.\n"
                "꒰ 💨 ꒱ - Rápida: Você dá um toque rápido na bola, dando uma aceleração forte em sua saída, pressionando o bloqueio adversário.\n"
                "꒰ 💥 ꒱ - Explosiva: Você mete um louco com esse toque e solta ele com tudo! Descarregando toda a sua força na saída da bola — tome cuidado para nada sair do seu controle.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: O tempo está passando. Se você não escolher o toque do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["forca"])
        view_forca = PainelForca(self.tecnica, arco, self.channel_id, self.autor_id)
        view_forca.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_forca)

    async def on_timeout(self):
        if self._finalizado or not self.mensagem_original:
            return
        await asyncio.sleep(1.5)
        _marcar_ponto_adversario(estado.get_match(self.channel_id))
        try:
            await self.mensagem_original.edit(embed=_embed_timeout_levantamento(), view=None)
        except Exception:
            pass


class PainelForca(discord.ui.View):
    def __init__(self, tecnica, arco, channel_id, autor_id):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.arco = arco
        self.channel_id = channel_id
        self.autor_id = autor_id
        self.mensagem_original = None
        self._finalizado = False

    @discord.ui.button(label="Suave", emoji="🍃", style=discord.ButtonStyle.secondary)
    async def botao_suave(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_zona(interaction, "suave")

    @discord.ui.button(label="Firme", emoji="🛡️", style=discord.ButtonStyle.primary)
    async def botao_firme(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_zona(interaction, "firme")

    @discord.ui.button(label="Rápida", emoji="💨", style=discord.ButtonStyle.primary)
    async def botao_rapida(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_zona(interaction, "rapida")

    @discord.ui.button(label="Explosiva", emoji="💥", style=discord.ButtonStyle.danger)
    async def botao_explosiva(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_zona(interaction, "explosiva")

    async def ir_para_zona(self, interaction, forca):
        chave_combo = f"{self.arco}_{forca}"
        combo_info = COMBINACOES.get(chave_combo, {"nome": "Second", "janela_ideal": 15.0, "tempo_reacao": "15s", "tem_apressada": True})
        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você já definiu o toque e a saída da bola, mas para qual região da quadra ela vai voar? Você tem apenas ``10 segundos`` para escolher a zona do levantamento!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ ⬅️ ꒱ - Entrada: Você joga a bola na ponta esquerda da rede, esperando que o ataque de entrada irá virar essa bola com tudo.\n"
                "꒰ ⬆️ ꒱ - Meio: Você apenas solta a bola no meio da rede, lançando ela no fogo cruzado entre o bloqueio e o corte!\n"
                "꒰ 🌀 ꒱ - Fundo: Manda a bola lá de trás da linha de ataque, surpreendendo o bloqueio e talvez até mesmo os atacantes!\n"
                "꒰ ➡️ ꒱ - Saída: Joga a bola lá na ponta direita atrás de você, onde você espera que o corte resolva tudo na força bruta.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: O tempo está passando. Se você não escolher a zona do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["zona"])
        view_zona = PainelZona(self.tecnica, combo_info, [], self.channel_id, self.autor_id)
        view_zona.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_zona)

    async def on_timeout(self):
        if self._finalizado or not self.mensagem_original:
            return
        await asyncio.sleep(1.5)
        _marcar_ponto_adversario(estado.get_match(self.channel_id))
        try:
            await self.mensagem_original.edit(embed=_embed_timeout_levantamento(), view=None)
        except Exception:
            pass


class PainelZona(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas, channel_id, autor_id):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas
        self.channel_id = channel_id
        self.autor_id = autor_id
        self.mensagem_original = None
        self._finalizado = False

    @discord.ui.button(label="Entrada", emoji="⬅️", style=discord.ButtonStyle.secondary)
    async def botao_entrada(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_profundidade(interaction, "entrada")

    @discord.ui.button(label="Meio", emoji="⬆️", style=discord.ButtonStyle.primary)
    async def botao_meio(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_profundidade(interaction, "meio")

    @discord.ui.button(label="Fundo", emoji="🌀", style=discord.ButtonStyle.secondary)
    async def botao_fundo(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_profundidade(interaction, "fundo")

    @discord.ui.button(label="Saída", emoji="➡️", style=discord.ButtonStyle.primary)
    async def botao_saida(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_profundidade(interaction, "saida")

    async def ir_para_profundidade(self, interaction, zona):
        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você já sabe onde você vai lançar a bola, mas o quão perto ou longe da rede ela vai parar? Você tem apenas ``10 segundos`` para escolher a profundidade do levantamento!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ 🧲 ꒱ - Colada: Você manda a bola bem colada na rede, apenas tome cuidado para não mandar colada demais e dar uma oportunidade de kill block grátis!\n"
                "꒰ 🛡️ ꒱ - Afastada: Você afasta a bola um pouco da rede para o seu atacante respirar um pouco e observar o bloqueio.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: O tempo está passando. Se você não escolher a profundidade do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["profundidade"])
        self.historico_zonas.append(zona)
        view_prof = PainelProfundidade(self.tecnica, self.combo_info, self.historico_zonas, self.channel_id, self.autor_id)
        view_prof.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_prof)

    async def on_timeout(self):
        if self._finalizado or not self.mensagem_original:
            return
        await asyncio.sleep(1.5)
        _marcar_ponto_adversario(estado.get_match(self.channel_id))
        try:
            await self.mensagem_original.edit(embed=_embed_timeout_levantamento(), view=None)
        except Exception:
            pass


class PainelProfundidade(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas, channel_id, autor_id):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas
        self.channel_id = channel_id
        self.autor_id = autor_id
        self.mensagem_original = None
        self._finalizado = False
        self.criar_botoes()

    def criar_botoes(self):
        self.clear_items()
        if "fundo" not in self.historico_zonas:
            botao_colada = discord.ui.Button(label="Colada", emoji="🧲", style=discord.ButtonStyle.secondary)
            botao_colada.callback = self.ir_para_ritmo_colada
            self.add_item(botao_colada)
        botao_afastada = discord.ui.Button(label="Afastada", emoji="🛡️", style=discord.ButtonStyle.secondary)
        botao_afastada.callback = self.ir_para_ritmo_afastada
        self.add_item(botao_afastada)

    async def ir_para_ritmo_colada(self, interaction: discord.Interaction):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_ritmo(interaction, "colada")

    async def ir_para_ritmo_afastada(self, interaction: discord.Interaction):
        if self._finalizado: return
        self._finalizado = True; self.stop()
        await self.ir_para_ritmo(interaction, "afastada")

    async def ir_para_ritmo(self, interaction, profundidade):
        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, o levantamento está quase no ponto — qual ritmo de entrada você vai ditar para o ataque? Você tem apenas ``10 segundos`` para escolher o ritmo!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ ⚡ ꒱ - Apressada: Você acelera o ritmo padrão da jogada, lembrando que levantamentos já rápidos não conseguem ser mais acelerados!\n"
                "꒰ ⚖️ ꒱ - Neutra: Você mantém o ritmo padrão da jogada, usando exatamente a janela base definida pelo levantamento.\n"
                "꒰ 🐢 ꒱ - Atrasada: Você segura o tempo e estica a espera até a janela lenta, dando mais tempo para seu atacante observar o bloqueio, pensar na vida e escolher o que vai fazer!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: O tempo está passando. Se você não escolher o ritmo do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["ritmo"])

        view_ritmo = PainelRitmo(self.tecnica, self.combo_info, profundidade, self.channel_id, self.autor_id)
        view_ritmo.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_ritmo)

    async def on_timeout(self):
        if self._finalizado or not self.mensagem_original:
            return
        await asyncio.sleep(1.5)
        _marcar_ponto_adversario(estado.get_match(self.channel_id))
        try:
            await self.mensagem_original.edit(embed=_embed_timeout_levantamento(), view=None)
        except Exception:
            pass


class PainelRitmo(discord.ui.View):
    def __init__(self, tecnica, combo_info, profundidade, channel_id, autor_id):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.profundidade = profundidade
        self.channel_id = channel_id
        self.autor_id = autor_id
        self.mensagem_original = None
        self._finalizado = False
        self.criar_botoes()

    def criar_botoes(self):
        self.clear_items()
        if self.combo_info["tem_apressada"]:
            b = discord.ui.Button(label="Apressada", emoji="⚡", style=discord.ButtonStyle.primary)
            b.callback = self.wrap("apressada")
            self.add_item(b)
        b = discord.ui.Button(label="Neutra", emoji="⚖️", style=discord.ButtonStyle.secondary)
        b.callback = self.wrap("neutra")
        self.add_item(b)
        b = discord.ui.Button(label="Atrasada", emoji="🐢", style=discord.ButtonStyle.secondary)
        b.callback = self.wrap("atrasada")
        self.add_item(b)

    def wrap(self, ritmo):
        async def callback(interaction: discord.Interaction):
            if self._finalizado: return
            self._finalizado = True; self.stop()
            await self.calcular_resultado_final(interaction, ritmo)
        return callback

    async def calcular_resultado_final(self, interaction, ritmo):
        match = estado.get_match(self.channel_id)
        jogador = obter_jogador(interaction.user.id)
        maestria_lev = jogador.get("maestria_levantamento", 5)
        tecnica = self.tecnica

        if tecnica == "toque":
            buff_tecnica = int(maestria_lev * 1.0)
        elif tecnica == "manchete":
            buff_tecnica = int(maestria_lev * 0.6)
        else:
            buff_tecnica = int(maestria_lev * 0.8)

        if ritmo == "apressada":
            buff_ritmo = 2
        elif ritmo == "atrasada":
            buff_ritmo = -1
        else:
            buff_ritmo = 0

        buff_prof = 1 if self.profundidade == "colada" else 0

        # Buff especial de CB (levantador)
        buff_cb = match.get("buffs_cb", {}).get("levantador", 0)

        dado_puro = random.randint(1, 10)
        buff_total = buff_tecnica + buff_ritmo + buff_prof + buff_cb
        valor_final = dado_puro + buff_total

        if valor_final <= 8:
            qualidade, cor = "ruim", discord.Color.dark_red()
        elif valor_final <= 12:
            qualidade, cor = "normal", discord.Color.light_grey()
        elif valor_final <= 16:
            qualidade, cor = "boa", discord.Color.green()
        else:
            qualidade, cor = "perfeita", discord.Color.gold()

        nome_combo = self.combo_info["nome"]
        janela_ideal = self.combo_info["janela_ideal"]
        tempo_reacao = self.combo_info["tempo_reacao"]

        if ritmo == "apressada":
            janela_ideal = max(2.0, janela_ideal - 3.0)
        elif ritmo == "atrasada":
            janela_ideal += 3.0

        match["timing_corte"][interaction.user.id] = {
            "timestamp": time.time(),
            "janela_ideal": janela_ideal,
            "qualidade": qualidade,
            "tempo_reacao": tempo_reacao,
            "buff_bloqueio": buff_total,
            "combo": nome_combo,
            "tecnica": tecnica,
            "ritmo": ritmo,
            "profundidade": self.profundidade,
        }

        imagem = IMAGENS_LEV.get(nome_combo.lower(), IMAGENS_LEV["second"]).get(qualidade, IMAGENS_LEV["second"]["normal"])

        extra_cb = f"\n꒰ 🙌 ꒱ - **Bônus de CB (levantador):** +{buff_cb}" if buff_cb else ""

        embed = discord.Embed(
            title=f"⭑₊˚꒰ 🙌 ꒱﹕ Levantamento {qualidade} ({nome_combo})!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você levantou com a técnica **{tecnica}**, arco **{nome_combo}**, "
                f"profundidade **{self.profundidade}** e ritmo **{ritmo}**! O levantamento saiu **{qualidade}**.{extra_cb}\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Dados\n\n"
                f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                f"꒰ 🌟 ꒱ - Buffs (técnica+ritmo+prof+cb): {buff_total}\n"
                f"꒰ 🎲 ꒱ - Dado tentado: 1d10+{buff_total}\n"
                f"꒰ 🍀 ꒱ - Valor final: {valor_final}\n"
                f"꒰ 💬 ꒱ - Observação: O atacante tem até ``{janela_ideal:.1f}s`` para cortar (``d!c``).\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
            ),
            color=cor
        )
        embed.set_image(url=imagem)
        await interaction.response.edit_message(embed=embed, view=None)

    async def on_timeout(self):
        if self._finalizado or not self.mensagem_original:
            return
        await asyncio.sleep(1.5)
        _marcar_ponto_adversario(estado.get_match(self.channel_id))
        try:
            await self.mensagem_original.edit(embed=_embed_timeout_levantamento(), view=None)
        except Exception:
            pass


# ---------- COG ----------

class Levantamento(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="l", aliases=["levantar", "levantamento", "set"], case_insensitive=True)
    async def levantar(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if not match["rally"]:
            # TODO: mensagem especial
            await ctx.send("❌ Você não pode levantar agora! Use `d!r-s` primeiro.", delete_after=5)
            return

        # Cancela timer silencioso (o jogador usou d!l a tempo)
        _cancelar_timer_levantamento(match)
        match["chance_ball"] = False

        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, O tempo passa enquanto a bola vem em sua direção, qual técnica você utilizará para levantar? Você tem apenas ``10 segundos`` para fazer essa escolha!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ 👊 ꒱ - Manchete: Com seus braços unidos, essa postura busca os extremos de tempo, podendo ser muito baixa ou muito alta; os levantamentos usados por essa técnica são executados com precisão inferior.\n"
                "꒰ 🙌 ꒱ - Toque: A postura padrão, onde você apenas levanta os seus braços na direção da bola e redireciona ela para o atacante; em geral, é a técnica mais segura.\n"
                "꒰ 🤾‍♂️ ꒱ - Com salto: Seus braços levantados mais uma vez, mas dessa vez você se impulsiona do chão para levantar essa bola. Esta técnica é a mais recomendada para bolas longas onde você precisa pular para alcançá-las ou quando precisa arriscar mais seus levantamentos.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: O tempo está passando. Se você não escolher a técnica de levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["tecnica"])
        view = PainelTecnica(ctx.channel.id, ctx.author.id)
        message = await ctx.send(embed=embed, view=view)
        view.mensagem_original = message


async def setup(bot):
    await bot.add_cog(Levantamento(bot))