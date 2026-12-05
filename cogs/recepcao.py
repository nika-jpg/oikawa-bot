import discord
from discord.ext import commands
import random
import asyncio

# --- IMAGENS DA RECEPÇÃO ---
IMAGENS_REC = {
    "manchete": {
        "perfeita": "https://i.postimg.cc/4y7WRSMR/hiantarec-ezgif-com-video-to-gif-converter.gif",
        "boa": "https://i.postimg.cc/0rgg0C7V/YTSave-to-You-Tube-Media-c-Ms-MYz9gmy8-All-Kageyama-Serves-001-2160ponline-video-cutter-com-ezgif-co.gif",
        "normal": "https://i.postimg.cc/d1V9FV3n/YTSave-to-You-Tube-Media-LY0Cn-WB9m-Ro-Karasuno-Vs-Tsubakihara-full-haikyuu-1st-match-moment-001-720.gif",
        "ruim": "https://i.postimg.cc/bY1jq78f/YTSave-to-You-Tube-Media-c-Ms-MYz9gmy8-All-Kageyama-Serves-001-2160ponline-video-cutter-com2-ezgif-c.gif",
        "ace": "https://i.postimg.cc/tRn4WvjB/YTSave-to-You-Tube-Media-c-Ms-MYz9gmy8-All-Kageyama-Serves-001-2160ponline-video-cutter-com1-ezgif-c.gif"
    },
    "por_cima": {
        "perfeita": "https://i.postimg.cc/mDzZ1QSn/FTi70gd9TUEl-L3r-DZWRonline-video-cutter-com-ezgif-com-video-to-gif-converter-(1).gif",
        "boa": "https://i.postimg.cc/mDzZ1QSn/FTi70gd9TUEl-L3r-DZWRonline-video-cutter-com-ezgif-com-video-to-gif-converter-(1).gif",
        "normal": "https://i.postimg.cc/xjJ5bm1Z/YTSave-to-You-Tube-Media-ur-Ad-QKYj-Xl-E-Nekoma-vs-Fukurodani-Nekoma-vs-Nohebi-Haikyuu-Viaje-a-la-ci.gif",
        "ruim": "https://i.postimg.cc/yY3NHQdb/YTSave-to-You-Tube-Media-LY0Cn-WB9m-Ro-Karasuno-Vs-Tsubakihara-full-haikyuu-1st-match-moment-001-720.gif",
        "ace": "https://i.postimg.cc/Pfpy8D5v/ezgif-com-video-to-gif-converter-(4).gif"
    }
}

# --- TELA 2: RESULTADO FINAL DA RECEPÇÃO ---
class BotoesFimRec(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

# --- TELA 1: BOTÕES DE TÉCNICA ---
class BotoesTecnica(discord.ui.View):
    def __init__(self, valor_saque, tempo):
        super().__init__(timeout=tempo)
        self.valor_saque = valor_saque # Agora recebemos o valor real do saque

    @discord.ui.button(label="Manchete", emoji="🖐️", style=discord.ButtonStyle.primary)
    async def botao_manchete(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_recepcao(interaction, "manchete")

    @discord.ui.button(label="Por cima", emoji="🙌", style=discord.ButtonStyle.danger)
    async def botao_por_cima(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_recepcao(interaction, "por_cima")

    async def executar_recepcao(self, interaction, tecnica):
        # Simulação de Dados
        maestria_rec = 5
        maestria_rec_saque = 5
        
        # Buffs Baseados na Técnica (Arredondando para não ter .0 no texto)
        if tecnica == "manchete":
            buff = int((maestria_rec * 0.4) + (maestria_rec_saque * 0.6))
        else: 
            buff = int(maestria_rec_saque)

        dado_puro = random.randint(1, 10)
        valor_final = dado_puro + buff
        
        # Qualidade da Recepção (Baseada no Dado Puro)
        if dado_puro <= 3:
            qualidade_rec = "ruim"
            tempo_levantamento = 5
        elif dado_puro <= 5:
            qualidade_rec = "normal"
            tempo_levantamento = 10
        elif dado_puro <= 7:
            qualidade_rec = "boa"
            tempo_levantamento = 10
        else:
            qualidade_rec = "perfeita"
            tempo_levantamento = 20
        
        # Lógica Correta do Ace: Se o valor final for MENOR que o saque, é Ace.
        if valor_final < self.valor_saque:
            qualidade_final = "ace"
            cor_embed = discord.Color.from_rgb(0, 0, 0) # Borda PRETA
        else:
            qualidade_final = qualidade_rec
            cor_embed = discord.Color.blue()

        # Título Adaptativo
        if tecnica == "manchete":
            titulo = "⭑₊˚꒰ :hand_splayed:  ꒱﹕ Você recepcionou por manchete!"
            texto_tecnica = "utilizando uma mescla das duas técnicas (40% Recepção, 60% Recepção de Saque)"
        else:
            titulo = "⭑₊˚꒰ :open_hands:  ꒱﹕ Você recepcionou por cima!"
            texto_tecnica = "utilizando todo seu conhecimento em recepção de saque pura"

        # Texto adaptativo para Ace
        if qualidade_final == "ace":
            texto_resultado = "A bola passou! O saque foi um **ACE** e o ponto é do adversário."
        else:
            texto_resultado = f"Sua recepção foi **{qualidade_final}**."

        embed = discord.Embed(
            title=titulo,
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você optou por receber esse saque por {tecnica.replace('_', ' ')}, {texto_tecnica}. {texto_resultado}\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Dados**\n\n"
                f"꒰🎰꒱ - **Puro:** {dado_puro}\n"
                f"꒰🌟꒱ - **Buffs:** {buff}\n"
                f"꒰🎲꒱ - **Dado tentado:** 1d10+{buff}\n"
                f"꒰🍀꒱ - **Valor final:** {valor_final}\n\n"
                f"꒰💬꒱ - **Observação:** O levantador tem {tempo_levantamento}s para levantar essa bola!"
            ),
            color=cor_embed
        )
        embed.set_image(url=IMAGENS_REC[tecnica].get(qualidade_final, IMAGENS_REC[tecnica]["normal"]))

        await interaction.response.edit_message(embed=embed, view=None)

    async def on_timeout(self):
        for child in self.children:
            child.disabled = True

# --- COMANDO PRINCIPAL DE RECEPÇÃO ---
class Recepcao(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="r-s")
    async def receber_saque(self, ctx):
        # Simulando o saque. Em breve isso virá do banco de dados.
        qualidade_saque = "normal" 
        valor_saque = random.randint(1, 10) # Valor do saque simulado (ex: 2)
        
        if qualidade_saque == "ruim": tempo = 5
        elif qualidade_saque == "normal": tempo = 10
        elif qualidade_saque == "boa": tempo = 10
        else: tempo = 20

        embed = discord.Embed(
            title="⭑₊˚𖦹﹕ㅤRecepção de Saque!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, a bola vem em sua direção, escolhe o tipo de técnica que você utilizará na sua recepção! Os seus buffs são baseados na técnica utilizada, sendo manchete usando a de recepção normal misturada com a de saque, enquanto a recepção por cima utiliza totalmente de seus buffs em recepção de saque pura!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "꒰ 🖐️ ꒱ - **Manchete:** Leva em consideração 40% de seus buffs de recepção normal e 60% de saques. Sendo a técnica ideal para saques padrões e viagens.\n\n"
                "꒰🙌 ꒱ - **Por cima:** A recepção por cima é a ténica mais usada contra saques flutuantes, ela leva em consideração apenas o seu atributo de recepção de saque.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                f"꒰💬꒱ - **Observação:** O tempo está passando. Você tem {tempo} segundos para escolher a técnica de sua recepção."
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url="https://postimg.cc/mhDc7CGb")
        
        view = BotoesTecnica(valor_saque, tempo)
        await ctx.send(embed=embed, view=view)

async def setup(bot):
    await bot.add_cog(Recepcao(bot))