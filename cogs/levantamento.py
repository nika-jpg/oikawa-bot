import discord
from discord.ext import commands
import random
import time
from database import obter_jogador
import estado

# --- IMAGENS DO LEVANTAMENTO (COMB + QUALIDADE) ---
IMAGENS_LEV = {
    "third": {
        "ruim": "https://i.postimg.cc/fRH0PLTv/ezgif-com-video-to-gif-converter-(11).gif",
        "normal": "https://i.postimg.cc/fRH0PLTv/ezgif-com-video-to-gif-converter-(11).gif", 
        "boa": "https://i.postimg.cc/vZGNzPc1/YTSave-to-You-Tube-Media-Ph-BMYSOBG9E-Karasuno-vs-Aoba-Johsai-Final-Haikyu-001-1080p3-ezgif-com-vide.gif",
        "perfeita": "https://i.postimg.cc/KzXL785W/YTSave-to-You-Tube-Media-w-OB7Bp-Gb-FT4-Oikawa-Tooru-Best-Plays-001-720p1-ezgif-com-video-to-gif-con.gif"
    },
    "second": {
        "ruim": "https://i.postimg.cc/J7bXCXNp/lev-ezgif-com-video-to-gif-converter.gif",
        "normal": "https://i.postimg.cc/SsbTnD0P/ezgif-com-video-to-gif-converter-(12).gif",
        "boa": "https://i.postimg.cc/W47j89mF/ezgif-com-video-to-gif-converter-(14).gif",
        "perfeita": "https://i.postimg.cc/mZ9462Sx/ezgif-com-video-to-gif-converter-(15).gif"
    },
    "first": {
        "ruim": "https://i.postimg.cc/hP3HSksL/ezgif-com-video-to-gif-converter-(16).gif",
        "normal": "https://i.postimg.cc/hP3HSksL/ezgif-com-video-to-gif-converter-(16).gif",
        "boa": "https://i.postimg.cc/hGDNDKmH/YTSave-to-You-Tube-Media-40G-AYF0d6o-The-Ultimate-SHOWDOWN-Karasuno-vs-Nekoma-highlights-haikyuu-ani.gif",
        "perfeita": "https://i.postimg.cc/pTQjqBmc/YTSave-to-You-Tube-Media-Ph-BMYSOBG9E-Karasuno-vs-Aoba-Johsai-Final-Haikyu-001-1080p2-ezgif-com-gif.gif"
    },
    "high": {
        "ruim": "https://i.postimg.cc/KjLrdsZr/giphy-(2).gif",
        "normal": "https://i.postimg.cc/TwBJNXXh/giphy-(3).gif",
        "boa": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif",
        "perfeita": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"
    },
    "minus": {
        "ruim": "https://i.postimg.cc/1X6cLY9d/giphy-(1).gif",
        "normal": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif",
        "boa": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif",
        "perfeita": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"
    }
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
    "rasa_explosiva": {"nome": "Minus", "tempo_total": "2s", "tem_apressada": False},
    "baixa_explosiva": {"nome": "Minus", "tempo_total": "2s", "tem_apressada": False},
    "rasa_rapida": {"nome": "Minus", "tempo_total": "2s", "tem_apressada": False},
    "baixa_rapida": {"nome": "First", "tempo_total": "10s", "tem_apressada": False},
    "rasa_firme": {"nome": "First", "tempo_total": "10s", "tem_apressada": False},
    "media_explosiva": {"nome": "First", "tempo_total": "10s", "tem_apressada": False},
    "media_firme": {"nome": "Second", "tempo_total": "15s", "tem_apressada": True},
    "baixa_firme": {"nome": "Second", "tempo_total": "15s", "tem_apressada": True},
    "media_rapida": {"nome": "Second", "tempo_total": "15s", "tem_apressada": True},
    "alta_firme": {"nome": "Third", "tempo_total": "20s", "tem_apressada": True},
    "media_suave": {"nome": "Third", "tempo_total": "20s", "tem_apressada": True},
    "baixa_suave": {"nome": "Third", "tempo_total": "20s", "tem_apressada": True},
    "alta_rapida": {"nome": "High", "tempo_total": "5s", "tem_apressada": False},
    "alta_explosiva": {"nome": "High", "tempo_total": "5s", "tem_apressada": False},
    "alta_suave": {"nome": "High", "tempo_total": "5s", "tem_apressada": False},
}

# (As classes PainelTecnica, Arco, Forca, Zona, Profundidade continuam iguais, vou omitir para focar no resultado final)
# ...
# (Cole aqui as classes PainelTecnica, PainelArco, PainelForca, PainelZona e PainelProfundidade do código anterior)
# ...

class PainelProfundidade(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas

    @discord.ui.button(label="Colada", emoji="🧲", style=discord.ButtonStyle.secondary)
    async def botao_colada(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_ritmo(interaction, "colada")
    @discord.ui.button(label="Afastada", emoji="🛡️", style=discord.ButtonStyle.secondary)
    async def botao_afastada(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_ritmo(interaction, "afastada")

    async def ir_para_ritmo(self, interaction, profundidade):
        self.profundidade = profundidade
        embed = discord.Embed(
            title="⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, o levantamento está quase no ponto — qual ritmo de entrada você vai ditar para o ataque? Você tem apenas ``10 segundos`` para escolher o ritmo!\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰⚡꒱ - __**Apressada:**__ Você acelera o ritmo padrão da jogada, lembrando que levantamentos já rápidos não conseguem ser mais acelerados!\n"
                "> ꒰⚖️꒱ - __**Neutra:**__ Você mantém o ritmo padrão da jogada, usando exatamente a janela base definida pelo levantamento.\n"
                "> ꒰🐢꒱ - __**Atrasada:**__ Você segura o tempo e estica a espera até a janela lenta, dando mais tempo para seu atacante observar o bloqueio, pensar na vida e escolher o que vai fazer!\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher o ritmo do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["ritmo"])
        
        view_ritmo = discord.ui.View(timeout=10.0)
        if self.combo_info["tem_apressada"]:
            botao_apressada = discord.ui.Button(label="Apressada", emoji="⚡", style=discord.ButtonStyle.primary)
            botao_apressada.callback = self.finalizar_levantamento_wrapper("apressada")
            view_ritmo.add_item(botao_apressada)

        botao_neutra = discord.ui.Button(label="Neutra", emoji="⚖️", style=discord.ButtonStyle.secondary)
        botao_neutra.callback = self.finalizar_levantamento_wrapper("neutra")
        view_ritmo.add_item(botao_neutra)

        botao_atrasada = discord.ui.Button(label="Atrasada", emoji="🐢", style=discord.ButtonStyle.secondary)
        botao_atrasada.callback = self.finalizar_levantamento_wrapper("atrasada")
        view_ritmo.add_item(botao_atrasada)

        await interaction.response.edit_message(embed=embed, view=view_ritmo)

    def finalizar_levantamento_wrapper(self, ritmo):
        async def callback(interaction: discord.Interaction):
            await self.calcular_resultado_final(interaction, ritmo)
        return callback

    async def calcular_resultado_final(self, interaction, ritmo):
        jogador = obter_jogador(interaction.user.id)
        maestria_lev = jogador.get("maestria_levantamento", 5)
        
        dado_puro = random.randint(1, 10)
        buff = maestria_lev
        valor_final = dado_puro + buff
        
        # --- DEFINE QUALIDADE E TEXTOS ---
        if dado_puro <= 3:
            qualidade = "ruim"
            cor = discord.Color.dark_red()
            texto_qual = "O levantamento foi **péssimo**! O seu atacante vai ter muita dificuldade para cortar esse levantamento, vamo querer treinar mais ne!"
        elif dado_puro <= 5:
            qualidade = "normal"
            cor = discord.Color.light_grey()
            texto_qual = "O levantamento foi **mediano**, o seu atacante pode cortar mas há muito espaço para melhora."
        elif dado_puro <= 7:
            qualidade = "boa"
            cor = discord.Color.green()
            texto_qual = "O levantamento foi **ótimo**! O seu atacante vai ter uma facilidade a mais para acertar essa bola, só faltou um pouco de ajuste no levantamento!"
        else:
            qualidade = "perfeita"
            cor = discord.Color.gold()
            texto_qual = "O levantamento foi **impecável**! O seu atacante tem uma facilidade bizarra para acertar essa bola! Ele só precisa mirar e cortar!"

        # --- TEXTO DA COMBINAÇÃO ---
        if self.combo_info["nome"] == "Second":
            texto_combo = "O segundo tempo acelera a bola e dificulta a leitura do bloqueio, aplicando um debuff de **-2** nele."
            debuff_comb = -2
        elif self.combo_info["nome"] == "Third":
            texto_combo = "O terceiro tempo é mais lento, permitindo que o bloqueio se prepare, aplicando um debuff de **-1** nele."
            debuff_comb = -1
        elif self.combo_info["nome"] == "First":
            texto_combo = "O primeiro tempo é rápido, mas não tanto quanto um high, aplicando um debuff de **-3**."
            debuff_comb = -3
        elif self.combo_info["nome"] == "High":
            texto_combo = "O high set é extremamente rápido, dificultando a leitura, aplicando um debuff de **-3**."
            debuff_comb = -3
        else: # Minus
            texto_combo = "O minus é o levantamento mais rápido, dando um debuff de **-4** no bloqueio."
            debuff_comb = -4

        # --- CÁLCULO DO BUFF DO BLOQUEIO ---
        if qualidade == "ruim": buff_qual = 4
        elif qualidade == "normal": buff_qual = 3
        elif qualidade == "boa": buff_qual = 2
        else: buff_qual = 0

        buff_final = buff_qual + debuff_comb
        
        texto_final_bloqueio = ""
        if buff_final > 0:
            texto_final_bloqueio = f"No fim, o bloqueio foi ajudado em **+{buff_final}**."
        elif buff_final < 0:
            texto_final_bloqueio = f"No fim, o bloqueio foi prejudicado em **{buff_final}**."
        else:
            texto_final_bloqueio = "No fim, os efeitos se anulam e o bloqueio fica neutro."

        # --- SALVA O ESTADO ---
        atraso_humano = 1.0 
        if self.combo_info["nome"] == "Minus": janela_secreta = 0.4 if ritmo == "neutra" else 1.0
        elif self.combo_info["nome"] == "First": janela_secreta = 2.5 if ritmo == "neutra" else 6.5
        elif self.combo_info["nome"] == "Second": janela_secreta = 3.5 if ritmo == "neutra" else 8.0
        elif self.combo_info["nome"] == "Third": janela_secreta = 5.5 if ritmo == "neutra" else 11.0
        else: janela_secreta = 1.0 if ritmo == "neutra" else 3.0

        estado.TIMING_CORTE[interaction.user.id] = {
            "timestamp": time.time(),
            "janela_ideal": janela_secreta + atraso_humano,
            "qualidade": qualidade,
            "tempo_reacao": self.combo_info["tempo_total"],
            "buff_bloqueio": buff_final
        }

        # --- MONTA O EMBED FINAL ---
        embed = discord.Embed(
            title=f"⭑₊˚꒰🙌 ꒱﹕ Você levantou por {self.tecnica} em {self.combo_info['nome']}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, {texto_qual}\n\n"
                f"{texto_combo} Entretanto, como o levantamento foi **{qualidade}**, ele já deixa claro a direção, concedendo um buff de **+{buff_qual}** no bloqueio. {texto_final_bloqueio}\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
                f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buff}\n"
                f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d10+{buff}\n"
                f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final}\n"
                f"> ꒰ 💬 ꒱ - __``Observação:``__ O corte tem até ``{self.combo_info['tempo_total']}`` para cortar (``d!c``)!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``"
            ),
            color=cor
        )
        embed.set_image(url=IMAGENS_LEV.get(self.combo_info["nome"].lower(), {}).get(qualidade, "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"))
        
        await interaction.response.edit_message(embed=embed, view=None)


class Levantamento(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="l")
    async def levantar(self, ctx):
        if ctx.author.id not in estado.RALLY_ATIVO:
            await ctx.send("❌ Você não pode levantar sem antes ter uma recepção ativa! Use `d!r-s` primeiro.", ephemeral=True)
            return
            
        del estado.RALLY_ATIVO[ctx.author.id]
        
        embed = discord.Embed(
            title="⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, O tempo passa enquanto a bola vem em sua direção, qual técnica você utilizará para levantar? Você tem apenas ``10 segundos`` para fazer essa escolha!\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰ 👊  ꒱ - __**Manchete:**__ Com seus braços unidos, essa postura busca os extremos de tempo, podendo ser muito baixa ou muito alta; os levantamentos usados por essa técnica são executados com precisão inferior.\n"
                "> ꒰🙌 ꒱ - __**Toque:**__ A postura padrão, onde você apenas levanta os seus braços na direção da bola e redireciona ela para o atacante; em geral, é a técnica mais segura.\n"
                "> ꒰🤾‍♂️ ꒱ - __**Com salto:**__ Seus braços levantados mais uma vez, mas dessa vez você se impulsiona do chão para levantar essa bola. Esta técnica é a mais recomendada para bolas longas onde você precisa pular para alcançá-las ou quando precisa arriscar mais seus levantamentos.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher a técnica de levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["tecnica"])
        await ctx.send(embed=embed, view=PainelTecnica())

async def setup(bot):
    await bot.add_cog(Levantamento(bot))