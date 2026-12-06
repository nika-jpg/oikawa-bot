import discord
from discord.ext import commands
import random
import asyncio
from database import obter_jogador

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

class BotoesFimRec(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

class BotoesTecnica(discord.ui.View):
    def __init__(self, valor_saque, tempo):
        super().__init__(timeout=tempo)
        self.valor_saque = valor_saque
        self.mensagem_original = None # Para o No Touch Ace

    @discord.ui.button(label="Manchete", emoji="🖐️", style=discord.ButtonStyle.primary)
    async def botao_manchete(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_recepcao(interaction, "manchete")

    @discord.ui.button(label="Por cima", emoji="🙌", style=discord.ButtonStyle.danger)
    async def botao_por_cima(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_recepcao(interaction, "por_cima")

    async def executar_recepcao(self, interaction, tecnica):
        # --- PEGANDO DADOS DO BANCO ---
        jogador = obter_jogador(interaction.user.id)
        maestria_rec = jogador.get("maestria_rec", 5)
        maestria_rec_saque = jogador.get("maestria_rec_saque", 5)
        
        if tecnica == "manchete":
            buff = int((maestria_rec * 0.4) + (maestria_rec_saque * 0.6))
            titulo = "⭑₊˚꒰ 🖐️ ꒱﹕ Você recepcionou por manchete!"
            texto_tecnica = "utilizando uma mescla das duas técnicas"
        else: 
            buff = int(maestria_rec_saque)
            titulo = "⭑₊˚꒰ 🙌 ꒱﹕ Você recepcionou por cima!"
            texto_tecnica = "utilizando todo seu conhecimento em recepção de saque pura"

        dado_puro = random.randint(1, 10)
        valor_final = dado_puro + buff
        
        # Qualidade e Cores
        if dado_puro <= 3:
            qualidade_rec = "ruim"
            tempo_levantamento = 5
            cor = discord.Color.dark_red()
        elif dado_puro <= 5:
            qualidade_rec = "normal"
            tempo_levantamento = 10
            cor = discord.Color.light_grey()
        elif dado_puro <= 7:
            qualidade_rec = "boa"
            tempo_levantamento = 10
            cor = discord.Color.green()
        else: 
            qualidade_rec = "perfeita"
            tempo_levantamento = 20
            cor = discord.Color.gold()
        
        # Lógica do Ace
        if valor_final < self.valor_saque:
            qualidade_final = "ace"
            cor = discord.Color.from_rgb(0, 0, 0) # Preto
            texto_principal = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, a bola passou! O saque foi um **ACE** e o ponto é do adversário. Você optou por receber por **{tecnica.replace('_', ' ')}**, {texto_tecnica}.\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
                f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buff}\n"
                f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d10+{buff}\n"
                f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final}\n"
                f"> ꒰ 💬 ꒱ - __``Observação:``__ O saque venceu a recepção."
            )
        else:
            qualidade_final = qualidade_rec
            vantagem = valor_final - self.valor_saque
            texto_principal = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, A sua recepção foi **{qualidade_rec}**! A diferença da sua recepção para o saque foi de **{vantagem}**! Você optou por receber esse saque por **{tecnica.replace('_', ' ')}**, {texto_tecnica}. Com isso tudo em mente, essa recepção deu a janela de ``{tempo_levantamento} segundos`` para a próxima ação ser realizada!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
                f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
                f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buff}\n"
                f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d10+{buff}\n"
                f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final}\n"
                f"> ꒰ 💬 ꒱ - __``Observação:``__ O levantador agora tem ``{tempo_levantamento} segundos`` para levantar (``d!l``). Você conseguiu ganhar do saque por {vantagem}!\n\n"
                "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``"
            )

        embed = discord.Embed(
            title=titulo,
            description=texto_principal,
            color=cor
        )
        embed.set_image(url=IMAGENS_REC[tecnica].get(qualidade_final, IMAGENS_REC[tecnica]["normal"]))

        await interaction.response.edit_message(embed=embed, view=None)

    async def on_timeout(self):
        # Se o tempo acabar e ninguém clicar, é No Touch Ace!
        if self.mensagem_original:
            embed_timeout = discord.Embed(
                title="⭑₊˚꒰ 🎯  ꒱﹕ No touch ace!",
                description=(
                    "⭑₊˚𖦹﹕ㅤParece que ninguém teve tempo de reação para receber esse saque e ele passou direto marcando um ponto grátis para a equipe que sacou! ``20 Segundos`` é muito tempo para apenas apreciar a vista, vamo querer por a cabeça de volta no jogo?\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "> ꒰💬꒱ - __``Observação:``__ Parece que ninguém recebeu, ponto direto do time que sacou!"
                ),
                color=discord.Color.from_rgb(0, 0, 0)
            )
            embed_timeout.set_image(url="https://i.postimg.cc/c4V0MYSk/ezgif-com-video-to-gif-converter-(5).gif")
            try:
                await self.mensagem_original.edit(embed=embed_timeout, view=None)
            except:
                pass


class Recepcao(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="r-s")
    async def receber_saque(self, ctx):
        # Simulando o saque para teste (o valor será guardado no futuro)
        qualidade_saque = "normal" 
        valor_saque = random.randint(1, 10) 
        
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
            color=discord.Color.from_rgb(255, 219, 88) # Amarelo Mostarda
        )
        embed.set_image(url="https://postimg.cc/mhDc7CGb")
        
        view = BotoesTecnica(valor_saque, tempo)
        # Salva a mensagem na view para o timeout poder editar
        message = await ctx.send(embed=embed, view=view)
        view.mensagem_original = message

async def setup(bot):
    await bot.add_cog(Recepcao(bot))