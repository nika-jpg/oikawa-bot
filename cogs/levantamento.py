import discord
from discord.ext import commands
import random, time, asyncio, estado
from database import obter_jogador, adicionar_exp
from utils import COR_TIMEOUT, gerenciar_timer, titulo_painel, descricao_painel

GIF_TIMEOUT_LEV = "https://i.postimg.cc/PJ2gB5K1/htyejpa-ZQke-U-ezgif-com-video-to-gif-converter.gif"

IMAGENS_PAINEIS = {
    "tecnica": "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExcHFkNTl4NHYxZjJubzlvOW5nYmI1OHF4OHczaW1wbWxnejRwOHF2bSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/KY2bvpCeeidj7rU9FT/giphy.gif",
    "arco": "https://i.postimg.cc/BQ5qqbDZ/arco.gif",
    "forca": "https://i.postimg.cc/g2QGYT4d/forca.gif",
    "zona": "https://i.postimg.cc/wvJrhWh1/zona.gif",
    "profundidade": "https://i.postimg.cc/G3W0TRrm/profundidade.gif",
    "ritmo": "https://i.postimg.cc/4dVJmQng/ritmo.gif"
}


def _embed_timeout_lev():
    return discord.Embed(
        title="⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!",
        description=(
            "⭑₊˚𖦹﹕ㅤAcho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente.\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - **Observação:** Ponto do time adversário"
        ),
        color=COR_TIMEOUT
    ).set_image(url=GIF_TIMEOUT_LEV)


def _marcar_ponto_adversario(match):
    match["rally"] = False
    match["chance_ball"] = False
    match["chance_ball_receber"] = False
    match["saque_atual"] = None
    match["buffs_cb"] = {"levantador": 0, "cortador": 0}


def _cancelar_timer_levantamento(match):
    if match.get("timer_levantamento"):
        match["timer_levantamento"].cancel()
        match["timer_levantamento"] = None
    match["levantamento_token"] = None


def calcular_qualidade(dado_puro, maestria, tecnica, tempo, buff_extra=0, dado_base=None):
    if dado_base is None:
        dado_base = 10 + (maestria * 3)
    valor_final = dado_puro + buff_extra

    if tecnica == "manchete" and tempo in ["first", "high", "minus"]: return "isolamento", valor_final
    if tecnica == "toque" and tempo in ["high", "minus"]: return "isolamento", valor_final

    req = {
        "third": {"r": 10, "n": 17, "b": 25, "p": 35},
        "second": {"r": 15, "n": 23, "b": 33, "p": 45},
        "first": {"r": 20, "n": 29, "b": 41, "p": 53},
        "high": {"r": 25, "n": 35, "b": 55, "p": 65},
        "minus": {"r": 30, "n": 45, "b": 60, "p": 70}
    }[tempo]

    if valor_final < req["r"]: qual = "isolamento"
    elif valor_final < req["n"]: qual = "ruim"
    elif valor_final < req["b"]: qual = "normal"
    elif valor_final < req["p"]: qual = "boa"
    else: qual = "perfeita"

    if tecnica == "salto":
        if tempo in ["third", "second"]:
            valor_final = int(valor_final * 0.85)
            if qual == "perfeita": qual = "boa"
            elif qual == "boa": qual = "normal"
            elif qual == "normal": qual = "ruim"
        elif tempo == "high" and qual in ["boa", "perfeita"]: qual = "normal"
        elif tempo == "minus" and qual in ["normal", "boa", "perfeita"]: qual = "ruim"

    return qual, valor_final


# -------------------- PAINEL SIMPLES --------------------

class PainelSimplesTecnica(discord.ui.View):
    def __init__(self, channel_id, autor_id):
        super().__init__(timeout=None)
        self.channel_id, self.autor_id = channel_id, autor_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Manchete", emoji="👊", style=discord.ButtonStyle.primary)
    async def b_man(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "manchete")
    @discord.ui.button(label="Toque", emoji="🙌", style=discord.ButtonStyle.secondary)
    async def b_toq(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "toque")
    @discord.ui.button(label="Com salto", emoji="🤾‍♂️", style=discord.ButtonStyle.danger)
    async def b_sal(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "salto")

    async def ir(self, interaction, tecnica):
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você se prepara para levantar"),
            description=descricao_painel(
                f"{interaction.user.mention}, a bola está em seus braços, mas você não quer arriscar uma jogada complexa. Escolha o tempo do seu levantamento simples. Você tem ``10 segundos``.",
                [("Tempos do Levantamento", [
                    ("⚡", "First", "Um levantamento rápido, que exige reflexos do atacante, mas não chega a ser um Minus."),
                    ("⚖️", "Second", "O equilíbrio perfeito. A bola sobe e desce em uma parábola segura."),
                    ("🐢", "Third", "A bola vai lá em cima. É lento e previsível, mas seguro."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        )
        v = PainelSimplesTempo(self.channel_id, self.autor_id, tecnica)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class PainelSimplesTempo(discord.ui.View):
    def __init__(self, channel_id, autor_id, tecnica):
        super().__init__(timeout=None)
        self.channel_id, self.autor_id, self.tecnica = channel_id, autor_id, tecnica
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="First", emoji="⚡", style=discord.ButtonStyle.primary)
    async def b_f(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.executar(i, "first")
    @discord.ui.button(label="Second", emoji="⚖️", style=discord.ButtonStyle.secondary)
    async def b_s(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.executar(i, "second")
    @discord.ui.button(label="Third", emoji="🐢", style=discord.ButtonStyle.secondary)
    async def b_t(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.executar(i, "third")

    async def executar(self, interaction, tempo):
        match = estado.get_match(self.channel_id)
        jog = obter_jogador(interaction.user.id)

        dados_lev = jog.get("maestria_levantamento", {"nivel": 0, "exp": 0})
        maestria = dados_lev["nivel"]

        dado_base = 10 + (maestria * 3)
        dado_puro = random.randint(1, dado_base)

        qual, val_final = calcular_qualidade(dado_puro, maestria, self.tecnica, tempo, dado_base=dado_base)
        if qual in ["boa", "perfeita"]:
            qual = "normal"

        cor = discord.Color.dark_red() if qual in ["isolamento", "ruim"] else discord.Color.light_grey() if qual == "normal" else discord.Color.green()
        janela = {"first": 10, "second": 15, "third": 20}[tempo]

        mapa_tempos = {"first": "Primeiro tempo", "second": "Segundo tempo", "third": "Terceiro tempo"}
        nome_tempo = mapa_tempos[tempo]

        if qual == "isolamento":
            desc = f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você tentou um {nome_tempo} simples, mas o controle falhou. A bola foi para fora! O ponto é do adversário."
            match["rally"] = False
        else:
            desc = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você levantou de forma simples usando a técnica **{self.tecnica}** no **{nome_tempo}**. "
                f"O levantamento saiu **{qual}**. Por ser uma jogada simples, o bloqueio já está preparado. O atacante tem ``{janela} segundos`` para cortar."
            )
            match["timing_corte"][interaction.user.id] = {
                "timestamp": time.time(),
                "janela_ideal": janela,
                "qualidade": qual,
                "tempo_reacao": f"{janela}s",
                "buff_bloqueio": 0,
                "combo": tempo.capitalize()
            }
            adicionar_exp(interaction.user.id, "maestria_levantamento", 50)

        nota_valor = ""
        if qual == "normal":
            nota_valor = " *(qualidade travada em normal por ser levantamento simples)*"

        embed = discord.Embed(
            title=titulo_painel("🙌", f"Você levantou por {self.tecnica.capitalize()} no {nome_tempo}"),
            description=(
                f"{desc}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d{dado_base}*\n"
                f"**꒰ 🌟 ꒱ -** __``Buffs:``__ *{maestria * 2}*\n"
                f"**꒰ 🍀 ꒱ -** __``Valor final:``__ *{val_final}*{nota_valor}"
            ),
            color=cor
        )
        await interaction.response.edit_message(embed=embed, view=None)


# -------------------- PAINEL COMPLEXO --------------------

class PainelTecnica(discord.ui.View):
    def __init__(self, channel_id, autor_id):
        super().__init__(timeout=None)
        self.channel_id, self.autor_id = channel_id, autor_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Manchete", emoji="👊", style=discord.ButtonStyle.primary)
    async def b_man(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "manchete")
    @discord.ui.button(label="Toque", emoji="🙌", style=discord.ButtonStyle.secondary)
    async def b_toq(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "toque")
    @discord.ui.button(label="Com salto", emoji="🤾‍♂️", style=discord.ButtonStyle.danger)
    async def b_sal(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "salto")

    async def ir(self, interaction, tecnica):
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{interaction.user.mention}, a bola está na sua mão e o bloqueio se prepara. Para onde você vai direcionar o seu arco? Você tem ``10 segundos``.",
                [("Arco do Levantamento", [
                    ("📉", "Rasa", "Um arco quase reto, com ganho vertical quase nulo. Ideal para fugir do bloqueio com rapidez."),
                    ("〰️", "Baixa", "Uma subida curta e direta, mantendo a essência da bola rápida."),
                    ("⤴️", "Média", "O meio-termo perfeito. A bola viaja equilibrada, dando controle ao atacante."),
                    ("🌤️", "Alta", "Manda a bola pro céu! Dá tempo do bloqueio tomar um café antes de pular."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["arco"])
        v = PainelArco(tecnica, self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class PainelArco(discord.ui.View):
    def __init__(self, tecnica, ch_id, aut_id):
        super().__init__(timeout=None)
        self.tecnica, self.channel_id, self.autor_id = tecnica, ch_id, aut_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Rasa", emoji="📉", style=discord.ButtonStyle.secondary)
    async def b_r(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "rasa")
    @discord.ui.button(label="Baixa", emoji="〰️", style=discord.ButtonStyle.primary)
    async def b_b(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "baixa")
    @discord.ui.button(label="Média", emoji="⤴️", style=discord.ButtonStyle.primary)
    async def b_m(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "media")
    @discord.ui.button(label="Alta", emoji="🌤️", style=discord.ButtonStyle.success)
    async def b_a(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "alta")

    async def ir(self, interaction, arco):
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{interaction.user.mention}, a trajetória já foi definida. Mas com qual força você vai soltar esse toque? ``10 segundos``.",
                [("Força do Levantamento", [
                    ("🍃", "Suave", "Um toque com carinho. A bola sai macia, exigindo mais controle de quem vai atacar."),
                    ("🛡️", "Firme", "Força exata. A bola não fica maluca e chega redondinha no atacante."),
                    ("💨", "Rápida", "Aceleração forte. Você pressiona a saída para ferrar com o bloqueio."),
                    ("💥", "Explosiva", "Você mete um louco e chuta o balde. Toda a força na bola — cuidado para não errar."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["forca"])
        v = PainelForca(self.tecnica, arco, self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class PainelForca(discord.ui.View):
    def __init__(self, tecnica, arco, ch_id, aut_id):
        super().__init__(timeout=None)
        self.tecnica, self.arco, self.channel_id, self.autor_id = tecnica, arco, ch_id, aut_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Suave", emoji="🍃", style=discord.ButtonStyle.secondary)
    async def b_s(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "suave")
    @discord.ui.button(label="Firme", emoji="🛡️", style=discord.ButtonStyle.primary)
    async def b_f(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "firme")
    @discord.ui.button(label="Rápida", emoji="💨", style=discord.ButtonStyle.primary)
    async def b_r(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "rapida")
    @discord.ui.button(label="Explosiva", emoji="💥", style=discord.ButtonStyle.danger)
    async def b_e(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "explosiva")

    async def ir(self, interaction, forca):
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{interaction.user.mention}, você solta a bola, mas para onde ela vai? Escolha a zona da quadra! ``10 segundos``.",
                [("Zona do Levantamento", [
                    ("⬅️", "Entrada", "A bola vai lá pra ponta esquerda. Esperando o atacante de entrada destruir."),
                    ("⬆️", "Meio", "Bola no fogo cruzado. O atacante de meio vai ter que ser rápido."),
                    ("🌀", "Fundo", "Uma bola de fundo para confundir o bloqueio e a defesa."),
                    ("➡️", "Saída", "A bola vai lá na ponta direita, onde a força bruta resolve tudo."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["zona"])
        v = PainelZona(self.tecnica, forca, self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class PainelZona(discord.ui.View):
    def __init__(self, tecnica, forca, ch_id, aut_id):
        super().__init__(timeout=None)
        self.tecnica, self.forca, self.channel_id, self.autor_id = tecnica, forca, ch_id, aut_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Entrada", emoji="⬅️", style=discord.ButtonStyle.secondary)
    async def b_e(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "entrada")
    @discord.ui.button(label="Meio", emoji="⬆️", style=discord.ButtonStyle.primary)
    async def b_m(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "meio")
    @discord.ui.button(label="Fundo", emoji="🌀", style=discord.ButtonStyle.secondary)
    async def b_f(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "fundo")
    @discord.ui.button(label="Saída", emoji="➡️", style=discord.ButtonStyle.primary)
    async def b_s(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "saida")

    async def ir(self, interaction, zona):
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{interaction.user.mention}, a bola está indo na direção certa. O quão perto ou longe da rede ela vai parar? ``10 segundos``.",
                [("Profundidade", [
                    ("🧲", "Colada", "Bem colada na rede. É arriscado, mas se o atacante acertar, o kill block é certo. O bloqueio ganha +1."),
                    ("🛡️", "Afastada", "Um pouco mais afastada. Dá espaço para o atacante respirar e ver o bloqueio."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["profundidade"])
        v = PainelProfundidade(self.tecnica, self.forca, zona, self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class PainelProfundidade(discord.ui.View):
    def __init__(self, tecnica, forca, zona, ch_id, aut_id):
        super().__init__(timeout=None)
        self.tecnica, self.forca, self.zona, self.channel_id, self.autor_id = tecnica, forca, zona, ch_id, aut_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Colada", emoji="🧲", style=discord.ButtonStyle.secondary)
    async def b_c(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "colada")
    @discord.ui.button(label="Afastada", emoji="🛡️", style=discord.ButtonStyle.secondary)
    async def b_a(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.ir(i, "afastada")

    async def ir(self, interaction, prof):
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{interaction.user.mention}, o levantamento está quase no ponto. Qual ritmo você vai ditar para o seu atacante? ``10 segundos``.",
                [("Ritmo do Levantamento", [
                    ("⚡", "Apressada", "Você acelera o ritmo. O atacante tem que voar na bola. Levantamentos rápidos não aceitam isso."),
                    ("⚖️", "Neutra", "O ritmo padrão. O tempo exato definido pela jogada."),
                    ("🐢", "Atrasada", "Você segura a bola no ar. O atacante tem mais tempo, mas o bloqueio também."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["ritmo"])
        v = PainelRitmo(self.tecnica, self.forca, self.zona, prof, self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class PainelRitmo(discord.ui.View):
    def __init__(self, tecnica, forca, zona, prof, ch_id, aut_id):
        super().__init__(timeout=None)
        self.tecnica, self.forca, self.zona, self.prof, self.channel_id, self.autor_id = tecnica, forca, zona, prof, ch_id, aut_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Apressada", emoji="⚡", style=discord.ButtonStyle.primary)
    async def b_ap(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.final(i, "apressada")
    @discord.ui.button(label="Neutra", emoji="⚖️", style=discord.ButtonStyle.secondary)
    async def b_ne(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.final(i, "neutra")
    @discord.ui.button(label="Atrasada", emoji="🐢", style=discord.ButtonStyle.secondary)
    async def b_at(self, i, b):
        if self._encerrada: return
        self.encerrar(); await self.final(i, "atrasada")

    async def final(self, interaction, ritmo):
        match = estado.get_match(self.channel_id)
        jog = obter_jogador(interaction.user.id)

        dados_lev = jog.get("maestria_levantamento", {"nivel": 0, "exp": 0})
        maestria = dados_lev["nivel"]

        dado_base = 10 + (maestria * 3)
        dado_puro = random.randint(1, dado_base)
        buff_cb = match.get("buffs_cb", {}).get("levantador", 0)

        combos = {
            "rasa_explosiva": "minus", "rasa_rapida": "minus", "baixa_explosiva": "minus",
            "baixa_rapida": "first", "rasa_firme": "first", "media_explosiva": "first",
            "media_firme": "second", "baixa_firme": "second", "media_rapida": "second",
            "alta_firme": "third", "media_suave": "third", "baixa_suave": "third",
            "alta_rapida": "high", "alta_explosiva": "high", "alta_suave": "high"
        }
        tempo = combos.get(f"{self.forca}_{ritmo}", "second")

        qual, val_final = calcular_qualidade(dado_puro, maestria, self.tecnica, tempo, buff_cb, dado_base=dado_base)

        mapa_tempos = {"minus": "Minus", "first": "Primeiro tempo", "second": "Segundo tempo", "third": "Terceiro tempo", "high": "High"}
        nome_tempo = mapa_tempos.get(tempo, "Segundo tempo")

        cor = discord.Color.light_grey()

        if qual == "isolamento":
            desc = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você tentou um **{nome_tempo}** usando a técnica **{self.tecnica}**, "
                f"mas a jogada deu muito errado. O seu controle não foi suficiente para segurar a bola. O levantamento foi **isolado** e o ponto é do adversário."
            )
            match["rally"] = False
            cor = discord.Color.dark_red()
        else:
            if qual == "ruim":
                texto_qualidade = "O levantamento saiu **ruim**. A jogada foi lida pelo bloqueio e o atacante vai ter que se virar."
                cor = discord.Color.dark_red()
            elif qual == "normal":
                texto_qualidade = "O levantamento foi **normal**. É uma jogada segura, mas o bloqueio consegue acompanhar a trajetória."
                cor = discord.Color.light_grey()
            elif qual == "boa":
                texto_qualidade = "O levantamento foi **boa**! A jogada funcionou perfeitamente e o atacante tem a faca e o queijo na mão."
                cor = discord.Color.green()
            else:
                texto_qualidade = "O levantamento foi **PERFEITA**! A bola caiu na mão do atacante, o bloqueio tá totalmente perdido!"
                cor = discord.Color.gold()

            texto_prof = ""
            if self.prof == "colada":
                texto_prof = " A bola foi colada na rede, então o bloqueio consegue acompanhar o corte e ganha **+1**."
            elif self.prof == "afastada":
                texto_prof = " A bola foi afastada da rede, dando mais espaço para o atacante respirar."

            texto_ritmo = ""
            if ritmo == "apressada":
                texto_ritmo = " O ritmo apressado pressiona o bloqueio, mas o atacante tem que ser ligeiro."
            elif ritmo == "atrasada":
                texto_ritmo = " O ritmo atrasado deu tempo pro atacante ver o bloqueio, mas o bloqueio também já tá esperando."

            janela_ideal = {"minus": 2, "first": 10, "second": 15, "third": 20, "high": 5}[tempo]
            if ritmo == "apressada": janela_ideal = max(2, janela_ideal - 3)
            elif ritmo == "atrasada": janela_ideal += 3

            desc = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você montou um **{nome_tempo}**. "
                f"{texto_qualidade}{texto_prof}{texto_ritmo} O atacante tem a janela de ``{janela_ideal} segundos`` para usar o ``d!c``."
            )

            match["timing_corte"][interaction.user.id] = {
                "timestamp": time.time(),
                "janela_ideal": janela_ideal,
                "qualidade": qual,
                "tempo_reacao": f"{janela_ideal}s",
                "buff_bloqueio": 1 if self.prof == "colada" else 0,
                "combo": nome_tempo
            }
            adicionar_exp(interaction.user.id, "maestria_levantamento", 50)

        embed = discord.Embed(
            title=titulo_painel("🙌", f"Você levantou por {self.tecnica.capitalize()} no {nome_tempo}"),
            description=(
                f"{desc}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d{dado_base}*\n"
                f"**꒰ 🌟 ꒱ -** __``Buffs:``__ *{buff_cb}*\n"
                f"**꒰ 🍀 ꒱ -** __``Valor final:``__ *{val_final}*"
            ),
            color=cor
        )
        await interaction.response.edit_message(embed=embed, view=None)


class BotoesLevantamento(discord.ui.View):
    def __init__(self, channel_id, autor_id):
        super().__init__(timeout=None)
        self.channel_id, self.autor_id = channel_id, autor_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0,
                            lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id)))
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Simples", emoji="🥴", style=discord.ButtonStyle.primary)
    async def b_simples(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você se prepara para levantar"),
            description=descricao_painel(
                f"{interaction.user.mention}, escolha a técnica para o levantamento simples.",
                [("Técnica do Levantamento", [
                    ("👊", "Manchete", "Técnica direta e segura para bolas mais baixas."),
                    ("🙌", "Toque", "Técnica clássica de levantamento, controlada."),
                    ("🤾‍♂️", "Com salto", "Você pula para levantar mais alto, exigindo mais precisão."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        )
        v = PainelSimplesTecnica(self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)

    @discord.ui.button(label="Complexo", emoji="🤓", style=discord.ButtonStyle.danger)
    async def b_complexo(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{interaction.user.mention}, qual técnica?",
                [("Técnica do Levantamento", [
                    ("👊", "Manchete", "Técnica direta e segura para bolas mais baixas."),
                    ("🙌", "Toque", "Técnica clássica de levantamento, controlada."),
                    ("🤾‍♂️", "Com salto", "Você pula para levantar mais alto, exigindo mais precisão."),
                ])],
                rodape="O tempo está passando. Se você não escolher em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["tecnica"])
        v = PainelTecnica(self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class Levantamento(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="l", aliases=["levantar", "levantamento"], case_insensitive=True)
    async def levantar(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if not match["rally"]:
            await ctx.send("❌ Você não pode levantar agora! Use `d!r-s` primeiro.", delete_after=5)
            return

        _cancelar_timer_levantamento(match)
        match["chance_ball"] = False

        embed = discord.Embed(
            title=titulo_painel("🙌", "Você prepara um levantamento"),
            description=descricao_painel(
                f"{ctx.author.mention}, a bola vem em sua direção. Você pode tentar uma jogada segura ou arriscar tudo em um levantamento complexo. O que vai ser?",
                [("Tipos de Levantamento", [
                    ("🥴", "Simples", "Sem painéis, qualidade travada no normal e sem bônus de timing. O básico que funciona."),
                    ("🤓", "Complexo", "Libera os painéis para buscar qualidades altas e timing. Para quem quer dominar a quadra."),
                ])],
                rodape="O cronômetro está rodando. Se a escolha não for feita em ``10 segundos``, o ponto vai para o time adversário."
            ),
            color=discord.Color.blue()
        )

        view = BotoesLevantamento(ctx.channel.id, ctx.author.id)
        message = await ctx.send(embed=embed, view=view)
        await view.iniciar(message)


async def setup(bot):
    await bot.add_cog(Levantamento(bot))