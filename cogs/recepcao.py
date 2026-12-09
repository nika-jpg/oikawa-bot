import discord
from discord.ext import commands
import random
import asyncio
from database import obter_jogador
import estado
from utils import COR_TIMEOUT, gerenciar_timer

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

COR_CB_AZUL = discord.Color.from_rgb(150, 206, 235)

async def timer_levantamento(channel, match, token):
    tempo = match.get("janela_levantamento", 10)
    await asyncio.sleep(tempo + 1.5)
    if match.get("levantamento_token") != token: return
    if not match["rally"]: return

    match["rally"] = False
    match["chance_ball"] = True
    token_cb = f"cb-{asyncio.get_event_loop().time()}"
    match["cb_token"] = token_cb

    embed_cb = discord.Embed(
        title="⭑₊˚꒰ 🏐 ꒱﹕ Você recebeu a bola mas ninguém quis levantar!",
        description=(
            "⭑₊˚𖦹﹕ㅤA bola foi recebida com sucesso mas parece que ninguém teve a coragem de levantar, mas ainda não é ponto do adversario! Vocês ainda podem manter a bola viva passando cb com ``d!r``\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - Observação: Use ``d!r`` em até 10 segundos para passar a bola!"
        ),
        color=COR_CB_AZUL
    )
    try: await channel.send(embed=embed_cb)
    except: return

    if match.get("timer_cb"):
        match["timer_cb"].cancel()
    match["timer_cb"] = asyncio.create_task(timer_cb(channel, match, token_cb))

async def timer_cb(channel, match, token):
    await asyncio.sleep(10 + 1.5)
    if match.get("cb_token") != token: return
    if not match["chance_ball"]: return

    match["chance_ball"] = False
    match["cb_token"] = None

    embed_ponto = discord.Embed(
        title="⭑₊˚꒰ 🏐 ꒱﹕ Ponto por chance ball!",
        description=(
            "⭑₊˚𖦹﹕ㅤEu sinceramente nem sei como isso acontece mas o seu time acabou de tomar um ponto por não passar a bola para o outro lado a tempo!\n\n"
            "꒰ 💬 ꒱ - Observação: Ponto direto do time adversário."
        ),
        color=COR_TIMEOUT
    )
    try: await channel.send(embed=embed_ponto)
    except: pass

async def timer_cb_receber(channel, match, token):
    await asyncio.sleep(20 + 1.5)
    if match.get("cb_receber_token") != token: return
    if not match["chance_ball_receber"]: return

    match["chance_ball_receber"] = False
    match["cb_receber_token"] = None

    embed_timeout = discord.Embed(
        title="⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!",
        description=(
            "⭑₊˚𖦹﹕ㅤEnquanto o saque vinha na sua direção, você estava apreciando a vida e pensando no futuro, fazendo tudo menos prestar atenção na bola e ela acaba acertando sua cara!\n\n"
            "꒰ 💬 ꒱ - Observação: Ponto do time adversário"
        ),
        color=COR_TIMEOUT
    )
    try: await channel.send(embed=embed_timeout)
    except: pass


class BotoesTecnica(discord.ui.View):
    def __init__(self, valor_saque, tempo, qualidade_saque, channel_id, is_cb=False, jogador_id=None):
        super().__init__(timeout=None)
        self.valor_saque = valor_saque
        self.qualidade_saque = qualidade_saque
        self.channel_id = channel_id
        self.is_cb = is_cb
        self.jogador_id = jogador_id
        self.tempo = tempo
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        embed_timeout = discord.Embed(
            title="⭑₊˚꒰ 🙌 ꒱﹕ Você pensou demais!",
            description=(
                "⭑₊˚𖦹﹕ㅤEnquanto o saque vinha na sua direção, você estava apreciando a vida e pensando no futuro, fazendo tudo menos prestar atenção na bola e ela acaba acertando sua cara!\n\n"
                "꒰ 💬 ꒱ - Observação: Ponto do time adversário"
            ),
            color=COR_TIMEOUT
        )
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, embed_timeout, self.tempo + 1.5)
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done():
            self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Manchete", emoji="🖐️", style=discord.ButtonStyle.primary)
    async def botao_manchete(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.executar_recepcao(interaction, "manchete")

    @discord.ui.button(label="Por cima", emoji="🙌", style=discord.ButtonStyle.danger)
    async def botao_por_cima(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.executar_recepcao(interaction, "por_cima")

    async def executar_recepcao(self, interaction, tecnica):
        match = estado.get_match(self.channel_id)
        if match.get("timer_saque"):
            match["timer_saque"].cancel()
            match["timer_saque"] = None
        if match.get("timer_cb_receber"):
            match["timer_cb_receber"].cancel()
            match["timer_cb_receber"] = None

        jogador = obter_jogador(interaction.user.id)
        maestria_rec = jogador.get("maestria_rec", 5)
        maestria_rec_saque = jogador.get("maestria_rec_saque", 5)

        if tecnica == "manchete":
            buff = int((maestria_rec * 0.4) + (maestria_rec_saque * 0.6))
            titulo = "⭑₊˚꒰ 🖐️ ꒱﹕ Você recepcionou por manchete!"
            texto_tecnica = "utilizando uma mescla das duas técnicas (40% rec normal + 60% rec de saque)"
        else:
            buff = int(maestria_rec_saque)
            titulo = "⭑₊˚꒰ 🙌 ꒱﹕ Você recepcionou por cima!"
            texto_tecnica = "utilizando todo seu conhecimento em recepção de saque pura"

        dado_puro = random.randint(1, 10)
        valor_final = dado_puro + buff

        if dado_puro <= 3:
            qualidade_rec = "ruim"; tempo_levantamento = 5; cor = discord.Color.dark_red()
        elif dado_puro <= 5:
            qualidade_rec = "normal"; tempo_levantamento = 10; cor = discord.Color.light_grey()
        elif dado_puro <= 7:
            qualidade_rec = "boa"; tempo_levantamento = 10; cor = discord.Color.green()
        else:
            qualidade_rec = "perfeita"; tempo_levantamento = 20; cor = discord.Color.gold()

        if valor_final < self.valor_saque:
            qualidade_final = "ace"
            cor = discord.Color.from_rgb(0, 0, 0)
            texto_principal = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, a bola passou! O saque foi um ACE e o ponto é do adversário. "
                f"Você optou por receber por {tecnica.replace('_', ' ')}, {texto_tecnica}.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Dados\n\n"
                f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                f"꒰ 🌟 ꒱ - Buffs: {buff}\n"
                f"꒰ 🎲 ꒱ - Dado tentado: 1d10+{buff}\n"
                f"꒰ 🍀 ꒱ - Valor final: {valor_final}\n"
                f"꒰ 💬 ꒱ - Observação: O saque venceu a recepção (saque: {self.valor_saque})."
            )
            match["rally"] = False
            match["saque_atual"] = None
            match["chance_ball_receber"] = False
            match["buffs_cb"] = {"levantador": 0, "cortador": 0}
        else:
            qualidade_final = qualidade_rec
            vantagem = valor_final - self.valor_saque

            if self.is_cb:
                if tecnica == "por_cima":
                    match["buffs_cb"] = {"levantador": 4, "cortador": 0}
                else:
                    match["buffs_cb"] = {"levantador": 0, "cortador": 2}
            else:
                match["buffs_cb"] = {"levantador": 0, "cortador": 0}

            match["rally"] = True
            match["saque_atual"] = None
            match["chance_ball_receber"] = False
            match["janela_levantamento"] = tempo_levantamento
            token_lev = f"lev-{asyncio.get_event_loop().time()}"
            match["levantamento_token"] = token_lev
            if match.get("timer_levantamento"):
                match["timer_levantamento"].cancel()
            match["timer_levantamento"] = asyncio.create_task(
                timer_levantamento(interaction.channel, match, token_lev)
            )

            if self.is_cb:
                texto_principal = (
                    f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, A sua recepção foi {qualidade_rec}! Você recebeu a chance ball perfeitamente! "
                    f"Essa recepção deu a janela de ``{tempo_levantamento} segundos`` para a próxima ação ser realizada!\n\n"
                    + ("꒰ 🙌 ꒱ - O levantador ganhou **+4 de buff** por receber CB com por cima!\n" if tecnica == "por_cima" else "꒰ 🖐️ ꒱ - O cortador ganhou **+2 de buff** por receber CB com manchete!\n")
                    + "\n"
                    "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                    "⭑₊˚ 🎲﹕ Dados\n\n"
                    f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                    f"꒰ 🌟 ꒱ - Buffs: {buff}\n"
                    f"꒰ 🎲 ꒱ - Dado tentado: 1d10+{buff}\n"
                    f"꒰ 🍀 ꒱ - Valor final: {valor_final}\n"
                    f"꒰ 💬 ꒱ - Observação: O levantador agora tem ``{tempo_levantamento} segundos`` para levantar (``d!l``)."
                )
            else:
                texto_principal = (
                    f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, A sua recepção foi {qualidade_rec}! A diferença da sua recepção para o saque foi de {vantagem}! "
                    f"Você optou por receber esse saque por {tecnica.replace('_', ' ')}, {texto_tecnica}. "
                    f"Com isso tudo em mente, essa recepção deu a janela de ``{tempo_levantamento} segundos`` para a próxima ação ser realizada!\n\n"
                    "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                    "⭑₊˚ 🎲﹕ Dados\n\n"
                    f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                    f"꒰ 🌟 ꒱ - Buffs: {buff}\n"
                    f"꒰ 🎲 ꒱ - Dado tentado: 1d10+{buff}\n"
                    f"꒰ 🍀 ꒱ - Valor final: {valor_final}\n"
                    f"꒰ 💬 ꒱ - Observação: O levantador agora tem ``{tempo_levantamento} segundos`` para levantar (``d!l``). Você conseguiu ganhar do saque por {vantagem}!"
                )

        embed = discord.Embed(title=titulo, description=texto_principal, color=cor)
        embed.set_image(url=IMAGENS_REC[tecnica].get(qualidade_final, IMAGENS_REC[tecnica]["normal"]))
        await interaction.response.edit_message(embed=embed, view=None)


class Recepcao(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="r-s", aliases=["recepção-saque", "recepcao-saque"], case_insensitive=True)
    async def receber_saque(self, ctx):
        match = estado.get_match(ctx.channel.id)

        if match["chance_ball_receber"]:
            valor_saque = random.randint(1, 10)
            tempo = 20
            titulo = "⭑₊˚꒰ 🏐 ꒱﹕ Você recebeu uma chance ball!"
            desc = (
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, Você observa a bola vindo lentamente para a sua quadra, "
                f"você tem tempo de sobra, escolha em até ``20 segundos`` como ira recepcionar a bola!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ **Botões**\n\n"
                "꒰ 🖐️ ꒱ - **Manchete:** A manchete é uma técnica que garante uma precisão e controle menor ao redirecionar a bola para o levantador, beneficiando o cortador no lugar.\n"
                "꒰ 🙌 ꒱ - **Por cima:** A recepção por cima nessa situação ira ajudar muito o seu levantador, dando mais tempo para ele pensar no que irá fazer.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ **Aviso de Tempo**\n\n"
                "꒰ 💬 ꒱ - **Observação:** O tempo está passando. Você tem ``20 segundos`` para escolher a técnica de sua recepção."
            )
            view = BotoesTecnica(valor_saque, tempo, "normal", ctx.channel.id, is_cb=True, jogador_id=ctx.author.id)
            token = f"cbr-{asyncio.get_event_loop().time()}"
            match["cb_receber_token"] = token
            if match.get("timer_cb_receber"):
                match["timer_cb_receber"].cancel()
            match["timer_cb_receber"] = asyncio.create_task(
                timer_cb_receber(ctx.channel, match, token)
            )
        else:
            saque = match.get("saque_atual")
            if not saque:
                await ctx.send("❌ Não há saque ativo para receber!", delete_after=5)
                return
            valor_saque = saque["valor"]
            qualidade_saque = saque["qualidade"]
            tempo = {"ruim": 5, "normal": 10, "boa": 10}.get(qualidade_saque, 20)
            titulo = "⭑₊˚꒰ 🏐 ꒱﹕ Recepção de Saque!"
            desc = (
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, a bola vem em sua direção, escolhe o tipo de técnica que você utilizará na sua recepção! "
                "Os seus buffs são baseados na técnica utilizada, sendo manchete usando a de recepção normal misturada com a de saque, "
                "enquanto a recepção por cima utiliza totalmente de seus buffs em recepção de saque pura!\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ 🖐️ ꒱ - Manchete: Leva em consideração 40% de seus buffs de recepção normal e 60% de saques. Sendo a técnica ideal para saques padrões e viagens.\n"
                "꒰ 🙌 ꒱ - Por cima: A recepção por cima é a técnica mais usada contra saques flutuantes, ela leva em consideração apenas o seu atributo de recepção de saque.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                f"꒰ 💬 ꒱ - Observação: O tempo está passando. Você tem {tempo} segundos para escolher a técnica de sua recepção."
            )
            view = BotoesTecnica(valor_saque, tempo, qualidade_saque, ctx.channel.id, is_cb=False, jogador_id=ctx.author.id)

        embed = discord.Embed(title=titulo, description=desc, color=COR_CB_AZUL if match["chance_ball_receber"] else discord.Color.from_rgb(255, 219, 88))
        embed.set_image(url="https://i.postimg.cc/mhDc7CGb/rec.jpg")
        message = await ctx.send(embed=embed, view=view)
        await view.iniciar(message)

    @commands.command(name="r", aliases=["passar", "cb"], case_insensitive=True)
    async def passar_cb(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if not match["chance_ball"]:
            await ctx.reply("❌ Não há nenhuma chance ball ativa para passar!", delete_after=5)
            return

        if match.get("timer_cb"):
            match["timer_cb"].cancel()
            match["timer_cb"] = None

        match["chance_ball"] = False
        match["chance_ball_receber"] = True
        match["cb_token"] = None

        embed = discord.Embed(
            title="⭑₊˚꒰ 🏐 ꒱﹕ Você passou uma chance ball!",
            description=(
                "⭑₊˚𖦹﹕ㅤVocê conseguiu manter a bola viva no rally passando ela para o outro lado da rede, agora o time adversário tem uma bola de graça vindo na direção deles!\n\n"
                "꒰ 💬 ꒱ - Observação: O time adversário deve usar ``d!r-s`` em até ``20 segundos`` para receber a bola!"
            ),
            color=COR_CB_AZUL
        )
        await ctx.send(embed=embed)

        token = f"cbr-{asyncio.get_event_loop().time()}"
        match["cb_receber_token"] = token
        if match.get("timer_cb_receber"):
            match["timer_cb_receber"].cancel()
        match["timer_cb_receber"] = asyncio.create_task(
            timer_cb_receber(ctx.channel, match, token)
        )

async def setup(bot):
    await bot.add_cog(Recepcao(bot))