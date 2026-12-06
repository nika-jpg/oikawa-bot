import discord
from discord.ext import commands
import random

# --- IMAGENS DO LEVANTAMENTO ---
IMAGENS = {
    "tecnica": "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExcHFkNTl4NHYxZjJubzlvOW5nYmI1OHF4OHczaW1wbWxnejRwOHF2bSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/KY2bvpCeeidj7rU9FT/giphy.gif",
    "arco": "https://i.postimg.cc/BQ5qqbDZ/ezgif-com-video-to-gif-converter-(7).gif",
    "forca": "https://i.postimg.cc/g2QGYT4d/ezgif-com-video-to-gif-converter-(8).gif",
    "zona": "https://i.postimg.cc/wvJrhWh1/ezgif-com-video-to-gif-converter-(9).gif",
    "profundidade": "https://i.postimg.cc/G3W0TRrm/ezgif-com-video-to-gif-converter-(6).gif",
    "ritmo": "https://i.postimg.cc/4dVJmQng/ezgif-com-video-to-gif-converter-(10).gif"
}

# --- DICIONÁRIO DE COMBINAÇÕES ---
COMBINACOES = {
    "rasa_explosiva": {"nome": "Minus", "janela": "0.4s", "tem_apressada": False},
    "baixa_explosiva": {"nome": "Minus", "janela": "0.4s", "tem_apressada": False},
    "rasa_rapida": {"nome": "Minus", "janela": "0.4s", "tem_apressada": False},
    
    "baixa_rapida": {"nome": "First", "janela": "2-3s", "tem_apressada": False},
    "rasa_firme": {"nome": "First", "janela": "2-3s", "tem_apressada": False},
    "media_explosiva": {"nome": "First", "janela": "2-3s", "tem_apressada": False},
    
    "media_firme": {"nome": "Second", "janela": "3-4s", "tem_apressada": True},
    "baixa_firme": {"nome": "Second", "janela": "3-4s", "tem_apressada": True},
    "media_rapida": {"nome": "Second", "janela": "3-4s", "tem_apressada": True},
    
    "alta_firme": {"nome": "Third", "janela": "5-6s", "tem_apressada": True},
    "media_suave": {"nome": "Third", "janela": "5-6s", "tem_apressada": True},
    "baixa_suave": {"nome": "Third", "janela": "5-6s", "tem_apressada": True},
    
    "alta_rapida": {"nome": "High", "janela": "1s", "tem_apressada": False},
    "alta_explosiva": {"nome": "High", "janela": "1s", "tem_apressada": False},
    "alta_suave": {"nome": "High", "janela": "1s", "tem_apressada": False},
}

# --- PAINEL 1: TÉCNICA ---
class PainelTecnica(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=10.0)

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
            title="⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, A sua técnica já foi escolhida, mas, com qual altura de arco você pretende aplicar na bola? Você tem apenas ``10 segundos`` para definir!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰📉꒱ - __**Rasa:**__ Um arco quase que reto.\n"
                "> ꒰〰️꒱ - __**Baixa:**__ Uma subida curta e direta.\n"
                "> ꒰⤴️꒱ - __**Média:**__ Um arco no meio-termo.\n"
                "> ꒰🌤️꒱ - __**Alta:**__ Uma bola com trajetória para cima.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha o arco em até ``10 segundos``, senão o ponto vai pro adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS["arco"])
        await interaction.response.edit_message(embed=embed, view=PainelArco(tecnica))


# --- PAINEL 2: ARCO ---
class PainelArco(discord.ui.View):
    def __init__(self, tecnica):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica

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
            title="⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, como você irá soltar essa bola? Escolha a força do toque!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "> ꒰🍃꒱ - __**Suave:**__ Um toque com carinho e cuidado.\n"
                "> ꒰🛡️꒱ - __**Firme:**__ Um toque firme e concreto.\n"
                "> ꒰💨꒱ - __**Rápida:**__ Toque rápido, acelerando a saída.\n"
                "> ꒰💥꒱ - __**Explosiva:**__ Solta a bola com tudo!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a força em até ``10 segundos``!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS["forca"])
        await interaction.response.edit_message(embed=embed, view=PainelForca(self.tecnica, arco))


# --- PAINEL 3: FORÇA ---
class PainelForca(discord.ui.View):
    def __init__(self, tecnica, arco):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.arco = arco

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
        combo_info = COMBINACOES.get(chave_combo, {"nome": "Second", "janela": "3-4s", "tem_apressada": True})
        
        embed = discord.Embed(
            title=f"⭑₊˚꒰🙌 ꒱﹕ Você combou um levantamento {combo_info['nome']}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, para qual região da quadra ela vai voar? Escolha a zona!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "> ꒰⬅️꒱ - __**Entrada:**__ Ponta esquerda da rede.\n"
                "> ꒰⬆️꒱ - __**Meio:**__ No meio da rede, fogo cruzado.\n"
                "> ꒰🌀꒱ - __**Fundo:**__ Lá de trás da linha de ataque.\n"
                "> ꒰➡️꒱ - __**Saída:**__ Ponta direita, força bruta.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a zona em até ``10 segundos``!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS["zona"])
        await interaction.response.edit_message(embed=embed, view=PainelZona(self.tecnica, combo_info, historico_zonas=[]))


# --- PAINEL 4: ZONA ---
class PainelZona(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas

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
            title="⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, o quão perto ou longe da rede ela vai parar? Escolha a profundidade!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "> ꒰🧲꒱ - __**Colada:**__ Bola bem colada na rede, cuidado com o kill block!\n"
                "> ꒰🛡️꒱ - __**Afastada:**__ Afasta a bola um pouco da rede para respirar.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a profundidade em até ``10 segundos``!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS["profundidade"])
        self.historico_zonas.append(zona)
        await interaction.response.edit_message(embed=embed, view=PainelProfundidade(self.tecnica, self.combo_info, self.historico_zonas, profundidade=None))


# --- PAINEL 5: PROFUNDIDADE ---
class PainelProfundidade(discord.ui.View):
    def __init__(self, tecnica, combo_info, historico_zonas, profundidade):
        super().__init__(timeout=10.0)
        self.tecnica = tecnica
        self.combo_info = combo_info
        self.historico_zonas = historico_zonas
        self.profundidade = profundidade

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
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, qual ritmo de entrada você vai ditar para o ataque?\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "> ꒰⚡꒱ - __**Apressada:**__ Acelera o ritmo padrão da jogada.\n"
                "> ꒰⚖️꒱ - __**Neutra:**__ Mantém o ritmo padrão da jogada.\n"
                "> ꒰🐢꒱ - __**Atrasada:**__ Segura o tempo e estica a espera.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha o ritmo em até ``10 segundos``!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS["ritmo"])
        
        # Criação dinâmica da View de Ritmo para esconder o botão "Apressada" se necessário
        view_ritmo = discord.ui.View(timeout=10.0)
        
        # Adiciona o botão "Apressada" apenas se a combinação permitir
        if self.combo_info["tem_apressada"]:
            botao_apressada = discord.ui.Button(label="Apressada", emoji="⚡", style=discord.ButtonStyle.primary)
            botao_apressada.callback = self.finalizar_levantamento_wrapper(interaction, "apressada")
            view_ritmo.add_item(botao_apressada)

        botao_neutra = discord.ui.Button(label="Neutra", emoji="⚖️", style=discord.ButtonStyle.secondary)
        botao_neutra.callback = self.finalizar_levantamento_wrapper(interaction, "neutra")
        view_ritmo.add_item(botao_neutra)

        botao_atrasada = discord.ui.Button(label="Atrasada", emoji="🐢", style=discord.ButtonStyle.secondary)
        botao_atrasada.callback = self.finalizar_levantamento_wrapper(interaction, "atrasada")
        view_ritmo.add_item(botao_atrasada)

        await interaction.response.edit_message(embed=embed, view=view_ritmo)

    # Função interna para criar o callback de cada botão de ritmo
    def finalizar_levantamento_wrapper(self, interaction_original, ritmo):
        async def callback(interaction: discord.Interaction):
            await self.calcular_resultado_final(interaction, ritmo)
        return callback

    async def calcular_resultado_final(self, interaction, ritmo):
        # Simulação de dados
        dado_puro = random.randint(1, 10)
        buff = 0 
        valor_final = dado_puro + buff
        
        # Qualidade e Janela de Tempo Base
        if dado_puro <= 3:
            qualidade = "ruim"
            cor = discord.Color.dark_red()
        elif dado_puro <= 5:
            qualidade = "normal"
            cor = discord.Color.light_grey()
        elif dado_puro <= 7:
            qualidade = "boa"
            cor = discord.Color.green()
        else:
            qualidade = "perfeita"
            cor = discord.Color.gold()

        # Ajuste da janela de tempo baseado na combinação
        janela_base = self.combo_info["janela"]
        if ritmo == "apressada" and self.combo_info["tem_apressada"]:
            janela_final = "2-3s" # Simplificação
        elif ritmo == "atrasada":
            janela_final = "10-12s" # Simplificação
        else:
            janela_final = janela_base

        # Cálculo de buffs de zona (simplificado para o exemplo)
        buff_bloqueio = 0
        if "meio" in self.historico_zonas: buff_bloqueio += 1
        if "fundo" in self.historico_zonas: buff_bloqueio -= 3
            
        embed = discord.Embed(
            title=f"⭑₊˚꒰🙌 ꒱﹕ Você executou um levantamento {ritmo}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, O seu levantamento saiu **{qualidade}**.\n"
                f"O ataque foi beneficiado com **{buff_bloqueio}** de buff no bloqueio adversário.\n"
                f"Devido à combinação **{self.combo_info['nome']}**, o corte tem até ``{janela_final}`` para cortar.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
                f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buff}\n"
                f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d10+{buff}\n"
                f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final}\n"
                f"> ꒰ 💬 ꒱ - __``Observação:``__ O corte tem até ``{janela_final}`` para cortar (``d!c``)!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``"
            ),
            color=cor
        )
        await interaction.response.edit_message(embed=embed, view=None)


# --- COMANDO PRINCIPAL ---
class Levantamento(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="l")
    async def levantar(self, ctx):
        embed = discord.Embed(
            title="⭑₊˚꒰🙌 ꒱﹕ Você prepara um levantamento de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, O tempo passa enquanto a bola vem em sua direção, qual técnica você utilizará para levantar?\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "> ꒰ 👊  ꒱ - __**Manchete:**__ Busca os extremos de tempo, precisão inferior.\n"
                "> ꒰🙌 ꒱ - __**Toque:**__ Postura padrão, mais seguro.\n"
                "> ꒰🤾‍♂️ ꒱ - __**Com salto:**__ Recomendado para bolas longas ou arriscadas.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Escolha a técnica em até ``10 segundos``!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGENS["tecnica"])
        await ctx.send(embed=embed, view=PainelTecnica())

async def setup(bot):
    await bot.add_cog(Levantamento(bot))