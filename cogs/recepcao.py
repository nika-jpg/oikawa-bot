import discord
from discord.ext import commands
import random, asyncio, estado
from database import obter_jogador, adicionar_exp
from utils import COR_TIMEOUT, COR_CB, gerenciar_timer
from action_log import registrar_acao

IMAGENS_REC = {
    "manchete": {
        "perfeita": "https://i.postimg.cc/4y7WRSMR/hiantarec.gif",
        "boa": "https://i.postimg.cc/0rgg0C7V/kageyama_serve.gif",
        "normal": "https://i.postimg.cc/d1V9FV3n/karasuno_match.gif",
        "ruim": "https://i.postimg.cc/bY1jq78f/kageyama_serve_2.gif",
        "ace": "https://i.postimg.cc/tRn4WvjB/kageyama_serve_3.gif"
    },
    "por_cima": {
        "perfeita": "https://i.postimg.cc/mDzZ1QSn/nekoma_vs.gif",
        "boa": "https://i.postimg.cc/mDzZ1QSn/nekoma_vs.gif",
        "normal": "https://i.postimg.cc/xjJ5bm1Z/nekoma_fukurodani.gif",
        "ruim": "https://i.postimg.cc/yY3NHQdb/karasuno_match.gif",
        "ace": "https://i.postimg.cc/Pfpy8D5v/ace.gif"
    }
}
GIF_PASSAR_CB = "https://i.postimg.cc/dQb8F8NY/cb_pass.gif"
GIF_TIMEOUT_REC = "https://i.postimg.cc/fyDsGFsN/nishinoya.gif"
GIF_REC_IMG = "https://i.postimg.cc/mhDc7CGb/rec.jpg"

async def timer_levantamento(channel, match, token):
    tempo = match.get("janela_levantamento", 10)
    await asyncio.sleep(tempo + 1.5)
    if match.get("levantamento_token") != token or not match["rally"]:
        return
    match["rally"] = False
    match["chance_ball"] = True
    match["cb_token"] = f"cb-{asyncio.get_event_loop().time()}"
    
    embed_cb = discord.Embed(
        title="⭑₊˚꒰ 🏐 ꒱﹕ Você recebeu a bola mas ninguém quis levantar!",
        description=(
            "⭑₊˚𖦹﹕ㅤA bola foi recebida com sucesso mas parece que ninguém teve a coragem de levantar, mas ainda não é ponto do adversario! Vocês ainda podem manter a bola viva passando cb com ``d!r``\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - **Observação:** Use ``d!r`` em até 10 segundos para passar a bola!"
        ),
        color=COR_CB
    )
    await channel.send(embed=embed_cb)
    match["timer_cb"] = asyncio.create_task(timer_cb(channel, match, match["cb_token"]))

async def timer_cb(channel, match, token):
    await asyncio.sleep(10 + 1.5)
    if match.get("cb_token") != token or not match["chance_ball"]:
        return
    match["chance_ball"] = False
    match["cb_token"] = None
    embed = discord.Embed(
        title="⭑₊˚꒰ 🏐 ꒱﹕ Ponto por chance ball!",
        description=(
            "⭑₊˚𖦹﹕ㅤEu sinceramente nem sei como isso acontece mas o seu time acabou de tomar um ponto por não passar a bola para o outro lado a tempo!\n\n"
            "꒰ 💬 ꒱ - **Observação:** Ponto direto do time adversário."
        ),
        color=COR_TIMEOUT
    )
    await channel.send(embed=embed)

async def timer_cb_receber(channel, match, token):
    await asyncio.sleep(20 + 1.5)
    if match.get("cb_receber_token") != token or not match["chance_ball_receber"]:
        return
    match["chance_ball_receber"] = False
    match["cb_receber_token"] = None
    embed = discord.Embed(
        title="⭑₊˚꒰ 🏐 ꒱﹕ Você pensou demais!",
        description=(
            "⭑₊˚𖦹﹕ㅤVocê se prepara para a recepção enquanto o saque vai na sua direção mas você simplesmente não escolhe a técnica da sua recepção e a bola so passa reto de você.\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - **Observação:** Ponto do time adversário"
        ),
        color=COR_TIMEOUT
    ).set_image(url=GIF_TIMEOUT_REC)
    await channel.send(embed=embed)

class BotoesTecnica(discord.ui.View):
    def __init__(self, valor_saque, tempo, channel_id, is_cb=False):
        super().__init__(timeout=None)
        self.valor_saque = valor_saque
        self.tempo = tempo
        self.channel_id = channel_id
        self.is_cb = is_cb
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        embed_timeout = discord.Embed(
            title="⭑₊˚꒰ 🏐 ꒱﹕ Você pensou demais!",
            description=(
                "⭑₊˚𖦹﹕ㅤVocê se prepara para a recepção enquanto o saque vai na sua direção mas você simplesmente não escolhe a técnica da sua recepção e a bola so passa reto de você.\n\n"
                "꒰ 💬 ꒱ - **Observação:** Ponto do time adversário"
            ),
            color=COR_TIMEOUT
        ).set_image(url=GIF_TIMEOUT_REC)
        self.task_timer = asyncio.create_task(gerenciar_timer(self, mensagem, embed_timeout, self.tempo + 1.5))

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

        dados_rec = jogador.get("maestria_rec", {"nivel": 0, "exp": 0})
        dados_rec_saque = jogador.get("maestria_rec_saque", {"nivel": 0, "exp": 0})

        maestria_rec = int(dados_rec.get("nivel", 0))
        maestria_rec_saque = int(dados_rec_saque.get("nivel", 0))

        dado_base = 10 + (maestria_rec_saque * 3)

        if tecnica == "manchete":
            titulo = "⭑₊˚꒰ 🖐️ ꒱﹕ Você recepcionou por manchete!"
            texto_tecnica = "usando a mescla das duas técnicas"
            nivel_efetivo = int((maestria_rec + maestria_rec_saque) / 2)
            dado_base = 10 + (nivel_efetivo * 3)
        else:
            titulo = "⭑₊˚꒰ 🙌 ꒱﹕ Você recepcionou por cima!"
            texto_tecnica = "usando seu conhecimento puro em recepção de saque"

        dado_puro = random.randint(1, dado_base)
        valor_final = dado_puro

        registrar_acao("recepcao", {
            "user_id": str(interaction.user.id),
            "user_name": str(interaction.user),
            "channel_id": str(self.channel_id),
            "tecnica": tecnica,
            "is_cb": self.is_cb,
            "maestria_rec": maestria_rec,
            "maestria_rec_saque": maestria_rec_saque,
            "nivel_efetivo": nivel_efetivo if tecnica == "manchete" else maestria_rec_saque,
            "dado_base": dado_base,
            "dado_puro": dado_puro,
            "valor_saque": self.valor_saque,
            "valor_final": valor_final,
        })

        if dado_puro <= (dado_base * 0.3):
            qualidade_rec = "ruim"; tempo_levantamento = 5; cor = discord.Color.dark_red()
        elif dado_puro <= (dado_base * 0.5):
            qualidade_rec = "normal"; tempo_levantamento = 10; cor = discord.Color.light_grey()
        elif dado_puro <= (dado_base * 0.7):
            qualidade_rec = "boa"; tempo_levantamento = 10; cor = discord.Color.green()
        else:
            qualidade_rec = "perfeita"; tempo_levantamento = 20; cor = discord.Color.gold()

        if valor_final < self.valor_saque:
            cor = discord.Color.from_rgb(0, 0, 0)
            desc = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, a bola passou! O saque foi um ACE e o ponto é do adversário. Você optou por {tecnica.replace('_', ' ')}, {texto_tecnica}.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d{dado_base}*\n"
                f"**꒰ 🍀 ꒱ -** __``Valor final:``__ *{valor_final}*\n"
                f"**꒰ 💬 ꒱ -** __``Obs:``__ *O saque venceu a recepção.*"
            )
            match["rally"] = False
            match["saque_atual"] = None
            match["chance_ball_receber"] = False
            match["buffs_cb"] = {"levantador": 0, "cortador": 0}
            url_img = IMAGENS_REC[tecnica].get("ace", IMAGENS_REC[tecnica]["ace"])
        else:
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
            match["timer_levantamento"] = asyncio.create_task(timer_levantamento(interaction.channel, match, token_lev))

            extra_cb = ""
            if self.is_cb:
                extra_cb = "\n**꒰ 🙌 ꒱ -** __``Bônus CB:``__ *O levantador ganhou +4 de buff!*" if tecnica == "por_cima" else "\n**꒰ 🖐️ ꒱ -** __``Bônus CB:``__ *O cortador ganhou +2 de buff!*"

            desc = (
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, A sua recepção foi {qualidade_rec}! Você recebeu a bola {texto_tecnica}. Essa recepção deu a janela de ``{tempo_levantamento} segundos`` para a próxima ação!{extra_cb}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d{dado_base}*\n"
                f"**꒰ 🍀 ꒱ -** __``Valor final:``__ *{valor_final}*\n"
                f"**꒰ 💬 ꒱ -** __``Obs:``__ *O levantador tem ``{tempo_levantamento}s`` para levantar (d!l). Vantagem de {vantagem}.*"
            )

            adicionar_exp(interaction.user.id, "maestria_rec_saque", 50)
            url_img = IMAGENS_REC[tecnica].get(qualidade_rec, IMAGENS_REC[tecnica]["normal"])

        embed = discord.Embed(title=titulo, description=desc, color=cor)
        embed.set_image(url=url_img)
        await interaction.response.edit_message(embed=embed, view=None)
        registrar_acao(interaction.user.id, "recepcao", {
            "tecnica": tecnica,
            "qualidade": qualidade_rec,
            "dado_puro": dado_puro,
            "dado_base": dado_base,
            "valor_final": valor_final,
            "tempo_levantamento": tempo_levantamento,
            "is_cb": self.is_cb
        })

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
            view = BotoesTecnica(valor_saque, tempo, ctx.channel.id, is_cb=True)
            token = f"cbr-{asyncio.get_event_loop().time()}"
            match["cb_receber_token"] = token
            if match.get("timer_cb_receber"):
                match["timer_cb_receber"].cancel()
            match["timer_cb_receber"] = asyncio.create_task(timer_cb_receber(ctx.channel, match, token))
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
            view = BotoesTecnica(valor_saque, tempo, ctx.channel.id, is_cb=False)

        embed = discord.Embed(title=titulo, description=desc, color=COR_CB if match["chance_ball_receber"] else discord.Color.from_rgb(255, 219, 88))
        embed.set_image(url=GIF_REC_IMG)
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
                "꒰ 💬 ꒱ - **Observação:** O time adversário deve usar ``d!r`` em até ``20 segundos`` para receber a bola!"
            ),
            color=COR_CB
        ).set_image(url=GIF_PASSAR_CB)
        await ctx.send(embed=embed)

        token = f"cbr-{asyncio.get_event_loop().time()}"
        match["cb_receber_token"] = token
        if match.get("timer_cb_receber"):
            match["timer_cb_receber"].cancel()
        match["timer_cb_receber"] = asyncio.create_task(timer_cb_receber(ctx.channel, match, token))

async def setup(bot):
    await bot.add_cog(Recepcao(bot))