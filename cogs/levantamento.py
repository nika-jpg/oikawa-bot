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

class PainelTecnica(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)
        self.mensagem_original = None

    @discord.ui.button(label="Manchete", emoji="👊", style=discord.ButtonStyle.primary)
    async def botao_manchete(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_arco(interaction, "manchete")
    @discord.ui.button(label="Toque", emoji="🙌", style=discord.ButtonStyle.secondary)
    async def botao_toque(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_arco(interaction, "toque")
    @discord.ui.button(label="Com salto", emoji="🤾‍♂️", style=discord.ButtonStyle.danger)
    async def botao_salto(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_arco(interaction, "salto")

    async def ir_para_arco(self, interaction, tecnica):
        embed = discord.Embed(
            title="**__⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{interaction.user.mention}, A sua técnica já foi escolhida, mas, com qual altura de arco você pretende aplicar na bola? Você tem apenas ``10 segundos`` para definir a escolha da altura de arco!_*\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰📉꒱ - __**Rasa:**__ Um arco quase que reto, com ganho vertical quase nulo. Normalmente utilizado para levantamentos rápidos para dificultar a vida do bloqueio.\n"
                "> ꒰〰️꒱ - __**Baixa:**__ Uma subida curta e direta, mantendo a essência da bola rápida mesmo ganhando um pouco mais de vertical.\n"
                "> ꒰⤴️꒱ - __**Média:**__ Um arco no meio-termo, onde a bola viaja por uma trajetória mediana e equilibrada, dando mais controle ao atacante.\n"
                "> ꒰🌤️꒱ - __**Alta:**__ Você manda a bola totalmente para cima que ao olhar todos ficam cegos! Uma bola com uma trajetória totalmente para cima, onde para acertar precisa ter uma boa noção de seus timings.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher o arco do levantamento em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["arco"])
        view_arco = PainelArco(tecnica)
        view_arco.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_arco)

    async def on_timeout(self):
        if self.mensagem_original:
            embed_timeout = discord.Embed(
                title="**__⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!__**",
                description=(
                    "> ⭑₊˚𖦹﹕ㅤ*_Acho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente._*\n\n"
                    "> ꒰ 💬 ꒱ - __``Observação:``__ *_Ponto do time adversário_"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            await self.mensagem_original.edit(embed=embed_timeout, view=None)

class PainelArco(discord.ui.View):
    def __init__(self, tecnica):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.mensagem_original = None

    @discord.ui.button(label="Rasa", emoji="📉", style=discord.ButtonStyle.secondary)
    async def botao_rasa(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_forca(interaction, "rasa")
    @discord.ui.button(label="Baixa", emoji="〰️", style=discord.ButtonStyle.primary)
    async def botao_baixa(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_forca(interaction, "baixa")
    @discord.ui.button(label="Média", emoji="⤴️", style=discord.ButtonStyle.primary)
    async def botao_media(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_forca(interaction, "media")
    @discord.ui.button(label="Alta", emoji="🌤️", style=discord.ButtonStyle.success)
    async def botao_alta(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_forca(interaction, "alta")

    async def ir_para_forca(self, interaction, arco):
        embed = discord.Embed(
            title="**__⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{interaction.user.mention}, Você já consegue imaginar a trajetória da bola, mas como você irá soltar essa bola? Você tem apenas ``10 segundos`` para escolher a força do seu toque!_*\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰🍃꒱ - __**Suave:**__ Um toque feito com carinho e cuidado.\n"
                "> ꒰🛡️꒱ - __**Firme:**__ Um toque firme e concreto.\n"
                "> ꒰💨꒱ - __**Rápida:**__ Toque rápido, acelerando a saída.\n"
                "> ꒰💥꒱ - __**Explosiva:**__ Solta a bola com tudo!\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher o toque em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["forca"])
        view_forca = PainelForca(self.tecnica, arco)
        view_forca.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_forca)

    async def on_timeout(self):
        if self.mensagem_original:
            embed_timeout = discord.Embed(
                title="**__⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!__**",
                description=(
                    "> ⭑₊˚𖦹﹕ㅤ*_Acho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente._*\n\n"
                    "> ꒰ 💬 ꒱ - __``Observação:``__ *_Ponto do time adversário_"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            await self.mensagem_original.edit(embed=embed_timeout, view=None)

class PainelForca(discord.ui.View):
    def __init__(self, tecnica, arco):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.arco = arco
        self.mensagem_original = None

    @discord.ui.button(label="Suave", emoji="🍃", style=discord.ButtonStyle.secondary)
    async def botao_suave(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_zona(interaction, "suave")
    @discord.ui.button(label="Firme", emoji="🛡️", style=discord.ButtonStyle.primary)
    async def botao_firme(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_zona(interaction, "firme")
    @discord.ui.button(label="Rápida", emoji="💨", style=discord.ButtonStyle.primary)
    async def botao_rapida(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_zona(interaction, "rapida")
    @discord.ui.button(label="Explosiva", emoji="💥", style=discord.ButtonStyle.danger)
    async def botao_explosiva(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_zona(interaction, "explosiva")

    async def ir_para_zona(self, interaction, forca):
        chave_combo = f"{self.arco}_{forca}"
        combo_info = COMBINACOES.get(chave_combo, {"nome": "Second", "tempo_total": "15s", "tem_apressada": True})
        embed = discord.Embed(
            title="**__⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{interaction.user.mention}, você já definiu o toque e a saída da bola, mas para qual região da quadra ela vai voar? Você tem apenas ``10 segundos`` para escolher a zona do levantamento!_*\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰⬅️꒱ - __**Entrada:**__ Você joga a bola na ponta esquerda da rede, esperando que o ataque de entrada irá virar essa bola com tudo.\n"
                "> ꒰⬆️꒱ - __**Meio:**__ Você apenas solta a bola no meio da rede, lançando ela no fogo cruzado entre o bloqueio e o corte!\n"
                "> ꒰🌀꒱ - __**Fundo:**__ Manda a bola lá de trás da linha de ataque, surpreendendo o bloqueio!\n"
                "> ꒰➡️꒱ - __**Saída:**__ Joga a bola lá na ponta direita atrás de você.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a zona do levantamento em até ``10 segundos``!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["zona"])
        view_zona = PainelZona(self.tecnica, combo_info, historico_zonas=[])
        view_zona.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_zona)

    async def on_timeout(self):
        if self.mensagem_original:
            embed_timeout = discord.Embed(
                title="**__⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!__**",
                description=(
                    "> ⭑₊˚𖦹﹕ㅤ*_Acho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente._*\n\n"
                    "> ꒰ 💬 ꒱ - __``Observação:``__ *_Ponto do time adversário_"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            await self.mensagem_original.edit(embed=embed_timeout, view=None)

class PainelZona(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas
        self.mensagem_original = None

    @discord.ui.button(label="Entrada", emoji="⬅️", style=discord.ButtonStyle.secondary)
    async def botao_entrada(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_profundidade(interaction, "entrada")
    @discord.ui.button(label="Meio", emoji="⬆️", style=discord.ButtonStyle.primary)
    async def botao_meio(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_profundidade(interaction, "meio")
    @discord.ui.button(label="Fundo", emoji="🌀", style=discord.ButtonStyle.secondary)
    async def botao_fundo(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_profundidade(interaction, "fundo")
    @discord.ui.button(label="Saída", emoji="➡️", style=discord.ButtonStyle.primary)
    async def botao_saida(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.ir_para_profundidade(interaction, "saida")

    async def ir_para_profundidade(self, interaction, zona):
        embed = discord.Embed(
            title="**__⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{interaction.user.mention}, você já sabe onde você vai lançar a bola, mas o quão perto ou longe da rede ela vai parar? Você tem apenas ``10 segundos`` para escolher a profundidade do levantamento!_*\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰🧲꒱ - __**Colada:**__ Você manda a bola bem colada na rede, apenas tome cuidado para não mandar colada demais e dar uma oportunidade de kill block grátis!\n"
                "> ꒰🛡️꒱ - __**Afastada:**__ Você afasta a bola um pouco da rede para o seu atacante respirar um pouco e observar o bloqueio.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher a profundidade em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS_PAINEIS["profundidade"])
        self.historico_zonas.append(zona)
        view_prof = PainelProfundidade(self.tecnica, self.combo_info, self.historico_zonas)
        view_prof.mensagem_original = interaction.message
        await interaction.response.edit_message(embed=embed, view=view_prof)

    async def on_timeout(self):
        if self.mensagem_original:
            embed_timeout = discord.Embed(
                title="**__⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!__**",
                description=(
                    "> ⭑₊˚𖦹﹕ㅤ*_Acho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente._*\n\n"
                    "> ꒰ 💬 ꒱ - __``Observação:``__ *_Ponto do time adversário_"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            await self.mensagem_original.edit(embed=embed_timeout, view=None)

class PainelProfundidade(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas
        self.mensagem_original = None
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
        await self.ir_para_ritmo(interaction, "colada")
    
    async def ir_para_ritmo_afastada(self, interaction: discord.Interaction):
        await self.ir_para_ritmo(interaction, "afastada")

    async def ir_para_ritmo(self, interaction, profundidade):
        self.profundidade = profundidade
        embed = discord.Embed(
            title="**__⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{interaction.user.mention}, o levantamento está quase no ponto — qual ritmo de entrada você vai ditar para o ataque? Você tem apenas ``10 segundos`` para escolher o ritmo!_*\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰⚡꒱ - __**Apressada:**__ Acelera o ritmo.\n"
                "> ꒰⚖️꒱ - __**Neutra:**__ Mantém o ritmo.\n"
                "> ꒰🐢꒱ - __**Atrasada:**__ Segura o tempo.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher o ritmo em até ``10 segundos``, será adicionado um ponto para o time adversário!"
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

        if dado_puro <= 3:
            qualidade = "ruim"
            cor = discord.Color.dark_red()
            texto_inicio = "o levantamento foi péssimo, o levantamento ruim favorece o bloqueio em +4 por não esconder nem um pouco do que irá fazer."
            buff_qual = 4
        elif dado_puro <= 5:
            qualidade = "normal"
            cor = discord.Color.light_grey()
            texto_inicio = "o levantamento foi normal, o levantamento mediano favorece o bloqueio em +3 por deixar claro a direção do ataque."
            buff_qual = 3
        elif dado_puro <= 7:
            qualidade = "boa"
            cor = discord.Color.green()
            texto_inicio = "o levantamento foi ótimo, o levantamento bom deixa o bloqueio um pouco perdido, concedendo um buff de +2."
            buff_qual = 2
        else:
            qualidade = "perfeita"
            cor = discord.Color.gold()
            texto_inicio = "o levantamento foi impecável, a bola saiu perfeita e pegou o bloqueio de surpresa, sem nenhuma direção vinda do levantamento."
            buff_qual = 0

        texto_profundidade = ""
        buff_prof = 0
        if self.profundidade == "colada":
            if qualidade == "ruim":
                texto_profundidade = "Você colou a bola na rede, mas não conseguiu controlar ela e a bola acaba caindo um pouco, dificultando a vida do corte em -2."
                buff_prof = 2
            elif qualidade == "normal":
                texto_profundidade = "Você colou a bola na rede, o que é uma opção arriscada, mas como o seu controle foi mediano, o bloqueio consegue acompanhar o corte, o que resulta em um +1 para o bloqueio."
                buff_prof = 1
            elif qualidade == "boa":
                texto_profundidade = "Você colou a bola na rede, o que surpreendeu o bloqueio e deu uma vantagem para o atacante."
                buff_prof = -1
            else:
                texto_profundidade = "Você colou a bola na rede de forma cirúrgica, dando uma facilidade a mais para o atacante acertar durante a passada."
                buff_prof = -2
        else:
            texto_profundidade = "Você afastou a bola da rede, dando mais espaço para o atacante respirar e observar o bloqueio."
            buff_prof = 0

        if self.combo_info["nome"] == "Second":
            texto_combo = "Além disso, o segundo tempo acelera mais a bola e dificulta a leitura do bloqueio a acompanhar o corte o que resulta em um debuff de -2 no bloqueio."
            debuff_comb = -2
        elif self.combo_info["nome"] == "Third":
            texto_combo = "Além disso, o terceiro tempo é mais lento, permitindo que o bloqueio se prepare, o que resulta em um debuff pequeno de -1 no bloqueio."
            debuff_comb = -1
        elif self.combo_info["nome"] == "First":
            texto_combo = "Além disso, o primeiro tempo acelera mais a bola e dificulta a leitura do bloqueio a acompanhar o corte o que resulta em um debuff de -3 no bloqueio."
            debuff_comb = -3
        elif self.combo_info["nome"] == "High":
            texto_combo = "Além disso, o high set é extremamente rápido, dificultando a leitura, aplicando um debuff de -3 no bloqueio."
            debuff_comb = -3
        else:
            texto_combo = "Além disso, o minus é o levantamento mais rápido, dando um debuff de -4 no bloqueio."
            debuff_comb = -4

        buff_final = buff_qual + buff_prof + debuff_comb
        
        if buff_final > 0:
            texto_fim = f"No fim, o bloqueio foi ajudado em +{buff_final} e o seu atacante vai ter que se esforçar muito para furar a muralha!"
        elif buff_final < 0:
            texto_fim = f"No fim, o bloqueio foi prejudicado em {buff_final} e o seu atacante tem facilidade total para acertar essa bola: é só mirar e cortar!"
        else:
            texto_fim = "No fim, os efeitos se anulam e o bloqueio fica neutro. O atacante tem uma chance justa!"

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

        embed = discord.Embed(
            title=f"**__⭑₊˚꒰🙌 ꒱﹕ Você levantou por {self.tecnica} em {self.combo_info['nome']}!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{interaction.user.mention}, {texto_inicio} {texto_profundidade} {texto_combo} {texto_fim}_*\n\n"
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

    async def on_timeout(self):
        if self.mensagem_original:
            embed_timeout = discord.Embed(
                title="**__⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!__**",
                description=(
                    "> ⭑₊˚𖦹﹕ㅤ*_Acho que 10 segundos era o suficiente para você fazer as escolhas do seu levantamento! Vamo querer escolher ou pensar mais rápido para não dar ponto de graça para o oponente._*\n\n"
                    "> ꒰ 💬 ꒱ - __``Observação:``__ *_Ponto do time adversário_"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            await self.mensagem_original.edit(embed=embed_timeout, view=None)

class Levantamento(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="l", aliases=["levantar", "levantamento", "set"])
    async def levantar(self, ctx):
        if ctx.author.id not in estado.RALLY_ATIVO:
            await ctx.send("❌ Você não pode levantar sem antes ter uma recepção ativa! Use `d!r-s` primeiro.", ephemeral=True)
            return
            
        del estado.RALLY_ATIVO[ctx.author.id]
        
        embed = discord.Embed(
            title="**__⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!__**",
            description=(
                f"> ⭑₊˚𖦹﹕ㅤ*_{ctx.author.mention}, O tempo passa enquanto a bola vem em sua direção, qual técnica você utilizará para levantar? Você tem apenas ``10 segundos`` para fazer essa escolha!_*\n\n"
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
        view = PainelTecnica()
        message = await ctx.send(embed=embed, view=view)
        view.mensagem_original = message

async def setup(bot):
    await bot.add_cog(Levantamento(bot))
