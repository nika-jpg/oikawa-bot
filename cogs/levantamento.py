import discord
from discord.ext import commands
import random, time, asyncio, estado
from database import obter_jogador
from utils import COR_TIMEOUT, gerenciar_timer

GIF_TIMEOUT_LEV = "https://i.postimg.cc/PJ2gB5K1/htyejpa-ZQke-U-ezgif-com-video-to-gif-converter.gif"
IMAGENS_PAINEIS = {
    "tecnica": "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExcHFkNTl4NHYxZjJubzlvOW5nYmI1OHF4OHczaW1wbWxnejRwOHF2bSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/KY2bvpCeeidj7rU9FT/giphy.gif",
    "arco": "https://i.postimg.cc/BQ5qqbDZ/ezgif-com-video-to-gif-converter-(7).gif",
    "forca": "https://i.postimg.cc/g2QGYT4d/ezgif-com-video-to-gif-converter-(8).gif",
    "zona": "https://i.postimg.cc/wvJrhWh1/ezgif-com-video-to-gif-converter-(9).gif",
    "profundidade": "https://i.postimg.cc/G3W0TRrm/ezgif-com-video-to-gif-converter-(6).gif",
    "ritmo": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"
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

def calcular_qualidade(dado_puro, maestria, tecnica, tempo, buff_extra=0):
    dado_base = 10 + (maestria * 3)
    valor_final = dado_puro + (maestria * 2) + buff_extra
    
    if tecnica == "manchete" and tempo in ["first", "high", "minus"]: 
        return "isolamento", valor_final
    if tecnica == "toque" and tempo in ["high", "minus"]: 
        return "isolamento", valor_final
    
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


class PainelSimplesTecnica(discord.ui.View):
    def __init__(self, channel_id, autor_id):
        super().__init__(timeout=None)
        self.channel_id, self.autor_id = channel_id, autor_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você se prepara para levantar!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, escolha o tempo (Simples).\n\n**꒰ ⚡ ꒱ -** __``First:``__ *Rápido.*\n**꒰ ⚖️ ꒱ -** __``Second:``__ *Equilibrado.*\n**꒰ 🐢 ꒱ -** __``Third:``__ *Lento.*",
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
        maestria = jog.get("maestria_levantamento", 0)
        dado_base = 10 + (maestria * 3)
        dado_puro = random.randint(1, dado_base)
        
        qual, val_final = calcular_qualidade(dado_puro, maestria, self.tecnica, tempo)
        if qual in ["boa", "perfeita"]:
            qual = "normal" # Teto Simples
            
        cor = discord.Color.dark_red() if qual in ["isolamento", "ruim"] else discord.Color.light_grey() if qual == "normal" else discord.Color.green()
        janela = {"first": 10, "second": 15, "third": 20}[tempo]
        
        if qual == "isolamento":
            desc = f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, o levantamento saiu descontrolado e foi para fora! O ponto é do adversário."
            match["rally"] = False
        else:
            desc = f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, o levantamento simples foi **{qual}**. O atacante tem ``{janela}s`` totais para cortar (sem bônus de timing)."
            match["timing_corte"][interaction.user.id] = {
                "timestamp": time.time(),
                "janela_ideal": janela,
                "qualidade": qual,
                "tempo_reacao": f"{janela}s",
                "buff_bloqueio": 0,
                "combo": tempo.capitalize()
            }
            
        embed = discord.Embed(
            title=f"⭑₊˚꒰ 🙌 ꒱﹕ Você levantou por {self.tecnica.capitalize()} no {tempo.capitalize()}!",
            description=(
                f"{desc}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d{dado_base}*\n"
                f"**꒰ 🌟 ꒱ -** __``Buffs:``__ *{maestria * 2}*\n"
                f"**꒰ 🍀 ꒱ -** __``Valor final:``__ *{val_final}*"
            ),
            color=cor
        )
        await interaction.response.edit_message(embed=embed, view=None)


class PainelTecnica(discord.ui.View):
    def __init__(self, channel_id, autor_id):
        super().__init__(timeout=None)
        self.channel_id, self.autor_id = channel_id, autor_id
        self._encerrada, self.task_timer, self.mensagem_original = False, None, None

    async def iniciar(self, msg):
        self.mensagem_original = msg
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual será o arco? (10s)\n\n**꒰ 📉 ꒱ -** __``Rasa:``__ *Arco reto.*\n**꒰ 〰️ ꒱ -** __``Baixa:``__ *Subida curta.*\n**꒰ ⤴️ ꒱ -** __``Média:``__ *Trajetória mediana.*\n**꒰ 🌤️ ꒱ -** __``Alta:``__ *Bola para cima.*",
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual a força? (10s)\n\n**꒰ 🍃 ꒱ -** __``Suave:``__ *Toque leve.*\n**꒰ 🛡️ ꒱ -** __``Firme:``__ *Força exata.*\n**꒰ 💨 ꒱ -** __``Rápida:``__ *Aceleração forte.*\n**꒰ 💥 ꒱ -** __``Explosiva:``__ *Toda a força.*",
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual a zona? (10s)\n\n**꒰ ⬅️ ꒱ -** __``Entrada:``__ *Ponta esquerda.*\n**꒰ ⬆️ ꒱ -** __``Meio:``__ *Meio da rede.*\n**꒰ 🌀 ꒱ -** __``Fundo:``__ *Atrás da linha.*\n**꒰ ➡️ ꒱ -** __``Saída:``__ *Ponta direita.*",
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual a profundidade? (10s)\n\n**꒰ 🧲 ꒱ -** __``Colada:``__ *Perto da rede (risco).*\n**꒰ 🛡️ ꒱ -** __``Afastada:``__ *Longe da rede.*",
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual o ritmo? (10s)\n\n**꒰ ⚡ ꒱ -** __``Apressada:``__ *Acelera a jogada.*\n**꒰ ⚖️ ꒱ -** __``Neutra:``__ *Ritmo padrão.*\n**꒰ 🐢 ꒱ -** __``Atrasada:``__ *Segura o tempo.*",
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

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
        maestria = jog.get("maestria_levantamento", 0)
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
        
        qual, val_final = calcular_qualidade(dado_puro, maestria, self.tecnica, tempo, buff_cb)
        
        if qual == "isolamento":
            desc = f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, o levantamento foi isolado! A bola foi para fora por falta de controle ou restrição da técnica."
            match["rally"] = False
            cor = discord.Color.dark_red()
            janela_ideal = 0
        else:
            janela_ideal = {"minus": 2, "first": 10, "second": 15, "third": 20, "high": 5}[tempo]
            if ritmo == "apressada": janela_ideal = max(2, janela_ideal - 3)
            elif ritmo == "atrasada": janela_ideal += 3
            
            efeito = "neutro"
            if self.prof == "colada": efeito = "+1 no bloqueio (arriscado)"
            elif tempo == "third": efeito = "-1 no bloqueio (lento)"
            
            desc = f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você montou um **{tempo.capitalize()} {qual}** com {efeito}. O atacante tem a janela de ``{janela_ideal}s`` para cortar."
            match["timing_corte"][interaction.user.id] = {
                "timestamp": time.time(),
                "janela_ideal": janela_ideal,
                "qualidade": qual,
                "tempo_reacao": f"{janela_ideal}s",
                "buff_bloqueio": 0,
                "combo": tempo.capitalize()
            }
            cor = discord.Color.green() if qual in ["boa", "perfeita"] else discord.Color.light_grey()
            
        embed = discord.Embed(
            title=f"⭑₊˚꒰ 🙌 ꒱﹕ Você levantou por {self.tecnica.capitalize()} no {tempo.capitalize()}!",
            description=(
                f"{desc}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d{dado_base}*\n"
                f"**꒰ 🌟 ꒱ -** __``Buffs:``__ *{maestria * 2 + buff_cb}*\n"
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
        self.task_timer = asyncio.create_task(gerenciar_timer(self, msg, _embed_timeout_lev(), 10.0, lambda: _marcar_ponto_adversario(estado.get_match(self.channel_id))))

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done(): self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Simples", emoji="🥴", style=discord.ButtonStyle.primary)
    async def b_simples(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você se prepara para levantar!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, escolha a técnica para o levantamento simples.\n\n**꒰ 👊 ꒱ -** __``Manchete``__\n**꒰ 🙌 ꒱ -** __``Toque``__\n**꒰ 🤾‍♂️ ꒱ -** __``Com salto``__",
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
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual técnica? (10s)\n\n**꒰ 👊 ꒱ -** __``Manchete``__\n**꒰ 🙌 ꒱ -** __``Toque``__\n**꒰ 🤾‍♂️ ꒱ -** __``Com salto``__",
            color=discord.Color.blue()
        ).set_image(url=IMAGENS_PAINEIS["tecnica"])
        v = PainelTecnica(self.channel_id, self.autor_id)
        await interaction.response.edit_message(embed=embed, view=v)
        await v.iniciar(interaction.message)


class Levantamento(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="l", aliases=["levantar", "levantamento", "set"], case_insensitive=True)
    async def levantar(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if not match["rally"]:
            await ctx.send("❌ Você não pode levantar agora! Use `d!r-s` primeiro.", delete_after=5)
            return

        _cancelar_timer_levantamento(match)
        match["chance_ball"] = False

        embed = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você prepara um levantamento!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, escolha o tipo de levantamento.\n\n"
                "**꒰ 🥴 ꒱ -** __``Simples:``__ *Sem painéis, qualidade travada em normal, sem bônus de timing.*\n"
                "**꒰ 🤓 ꒱ -** __``Complexo:``__ *Libera os painéis para buscar qualidades altas e timing.*"
            ),
            color=discord.Color.blue()
        )
        view = BotoesLevantamento(ctx.channel.id, ctx.author.id)
        message = await ctx.send(embed=embed, view=view)
        await view.iniciar(message)

async def setup(bot):
    await bot.add_cog(Levantamento(bot))