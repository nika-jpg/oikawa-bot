import discord
from discord.ext import commands
import random, time, asyncio, estado
from database import obter_jogador, adicionar_exp
from utils import COR_TIMEOUT, gerenciar_timer, titulo_painel, descricao_painel

IMAGEM_CORTE = "https://i.postimg.cc/G3W0TRrm/corte.gif"
GIF_TIMEOUT_CORTE = "https://i.postimg.cc/xTsQZtFJ/YTSave-to-You-Tube-Media-l-Fmwu-Jr-WR-E-Forgot-to-Spike-HAIKYU-TO-THE-TOP-001-720p1-ezgif-com-video.gif"

def _embed_timeout_corte():
    return discord.Embed(
        title="⭑₊˚꒰ ✂️  ꒱﹕ Você pensou demais!",
        description=(
            "⭑₊˚𖦹﹕ㅤVocê fez toda a preparação do seu corte mas esqueceu de completar a ação, fica de lição e na proxima vez ve se lembra de terminar de cortar.\n\n"
            "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
            "꒰ 💬 ꒱ - **Observação:** Ponto do time adversário"
        ),
        color=COR_TIMEOUT
    ).set_image(url=GIF_TIMEOUT_CORTE)

class BotoesForcaCorte(discord.ui.View):
    def __init__(self, dados_lev, maestria_corte, ch_id, buff_cb):
        super().__init__(timeout=None)
        self.dados_lev = dados_lev
        self.maestria_corte = maestria_corte
        self.channel_id = ch_id
        self.buff_cb = buff_cb
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, _embed_timeout_corte(), 10.0)
        )

    def encerrar(self):
        self._encerrada = True
        if self.task_timer and not self.task_timer.done():
            self.task_timer.cancel()
        self.stop()

    @discord.ui.button(label="Baixa", emoji="🕊️", style=discord.ButtonStyle.secondary)
    async def botao_baixa(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.executar_corte(interaction, "Baixa", -3)

    @discord.ui.button(label="Média", emoji="🟡", style=discord.ButtonStyle.primary)
    async def botao_media(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.executar_corte(interaction, "Média", 0)

    @discord.ui.button(label="Alta", emoji="💥", style=discord.ButtonStyle.danger)
    async def botao_alta(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        await self.executar_corte(interaction, "Alta", 2)

    @discord.ui.button(label="Máxima", emoji="💣", style=discord.ButtonStyle.danger)
    async def botao_maxima(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self._encerrada: return
        self.encerrar()
        if random.random() <= 0.50:
            await self.executar_corte(interaction, "Máxima", 4)
        else:
            embed = discord.Embed(
                title="⭑₊˚꒰ ✂️  ꒱﹕ Você executou um corte Máximo!",
                description=(
                    f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você tentou cravar a bola no chão com a força máxima, mas ERROU! A bola foi para fora e o ponto é do adversário.\n\n"
                    "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•"
                ),
                color=discord.Color.dark_red()
            )
            await interaction.response.edit_message(embed=embed, view=None)
            match = estado.get_match(self.channel_id)
            match["corte_ativo"][interaction.user.id] = False
            match["buffs_cb"] = {"levantador": 0, "cortador": 0}

    async def executar_corte(self, interaction, nome_forca, buff_forca):
        match = estado.get_match(self.channel_id)
        dado_puro = random.randint(1, 10)
        buff_total = self.maestria_corte + buff_forca + self.buff_cb
        valor_final = dado_puro + buff_total
        bonus_perfeito = 0
        
        if valor_final >= 15:
            bonus_perfeito = random.randint(0, 4)
            valor_final += bonus_perfeito

        if valor_final <= 5:
            qualidade, cor = "ruim", discord.Color.dark_red()
            texto_mira = "Seu corte foi executado de maneira ruim, você quase não acertou a bola."
        elif valor_final <= 10:
            qualidade, cor = "normal", discord.Color.light_grey()
            texto_mira = "Seu corte foi executado de maneira mediana, onde ainda tem muito espaço para melhorar."
        elif valor_final <= 14:
            qualidade, cor = "boa", discord.Color.green()
            texto_mira = "Seu corte foi executado de maneira boa, encaixando uma bela pancada na bola."
        else:
            qualidade, cor = "perfeita", discord.Color.gold()
            texto_mira = f"Seu corte foi executado de forma impecável e você recebeu um bônus de +{bonus_perfeito} por isso!"

        if buff_forca > 0:
            texto_bonus = f"Você recebeu um bônus de +{buff_forca} pela força {nome_forca}."
        elif buff_forca < 0:
            texto_bonus = f"Você foi penalizado em {buff_forca} pela força {nome_forca}."
        else:
            texto_bonus = "Você não recebeu bônus de força, mas pelo menos também não foi penalizado."

        texto_cb = f"\n**꒰ 🖐️ ꒱ -** __``Bônus CB:``__ *+{self.buff_cb}*" if self.buff_cb else ""

        embed = discord.Embed(
            title=f"⭑₊˚꒰ ✂️  ꒱﹕ Você executou um corte {qualidade}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, seu corte de força **{nome_forca}** resultou em **{valor_final}**. {texto_mira} {texto_bonus}{texto_cb}\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "**__⭑₊˚ 🎲﹕ Dados__**\n\n"
                f"**꒰ 🎰 ꒱ -** __``Puro:``__ *{dado_puro}*\n"
                f"**꒰ 🌟 ꒱ -** __``Buffs:``__ *{buff_total}*\n"
                f"**꒰ 🎲 ꒱ -** __``Dado tentado:``__ *1d10+{buff_total}*\n"
                f"**꒰ 🍀 ꒱ -** __``Valor final:``__ *{valor_final}*\n"
                f"**꒰ 💬 ꒱ -** __``Obs:``__ *O bloqueio tem até ``{self.dados_lev['tempo_reacao']}`` para reagir.*"
            ),
            color=cor
        )
        await interaction.response.edit_message(embed=embed, view=None)
        
        match["buffs_cb"]["cortador"] = 0
        match["corte_ativo"][interaction.user.id] = True
        
        # Adiciona EXP por cortar
        adicionar_exp(interaction.user.id, "maestria_corte", 50)

class Corte(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="c", aliases=["a", "spike", "corte", "cortar", "atacar"], case_insensitive=True)
    async def cortar(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if ctx.author.id not in match["timing_corte"]:
            await ctx.reply("❌ Você não pode cortar sem um levantamento ativo!")
            return

        dados_lev = match["timing_corte"][ctx.author.id]
        tempo_passado = time.time() - dados_lev["timestamp"]
        janela_ideal = dados_lev["janela_ideal"]

        margem_erro = 1.0
        if tempo_passado < (janela_ideal - margem_erro):
            await ctx.reply(f"❌ **Muito rápido!** Você cortou em {tempo_passado:.1f}s. O bloqueio te pegou de surpresa.")
            del match["timing_corte"][ctx.author.id]
            return
        elif tempo_passado > (janela_ideal + margem_erro):
            await ctx.reply(f"❌ **Muito lento!** Você cortou em {tempo_passado:.1f}s. A bola já caiu no chão.")
            del match["timing_corte"][ctx.author.id]
            return

        del match["timing_corte"][ctx.author.id]

        jogador = obter_jogador(ctx.author.id)
        
        # CORREÇÃO AQUI: Puxando o nivel do dicionário
        dados_corte = jogador.get("maestria_corte", {"nivel": 0, "exp": 0})
        maestria_corte = dados_corte["nivel"]
        
        buff_cb = match.get("buffs_cb", {}).get("cortador", 0)

        descricao = descricao_painel(
            f"{ctx.author.mention}, com quanta força você vai acertar essa bola? Você tem ``10 segundos`` para decidir.",
            [("Força do Corte", [
                "**_꒰ 🕊️ ꒱ - Baixa:_** *_Debuff -3_*",
                "**_꒰ 🟡 ꒱ - Média:_** *_Equilíbrio_*",
                "**_꒰ 💥 ꒱ - Alta:_** *_Buff +2_*",
                "**_꒰ 💣 ꒱ - Máxima:_** *_Buff +4 com 50% de chance de acerto_*"
            ])],
            rodape="**_꒰ 💬 ꒱ - Atenção:_** *_O cronômetro está rodando. Se a escolha não for feita em ``10 segundos``, o ponto vai para o time adversário_*"
        )

        embed = discord.Embed(
            title=titulo_painel("✂️", "Você prepara um corte"),
            description=descricao,
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGEM_CORTE)

        view = BotoesForcaCorte(dados_lev, maestria_corte, ctx.channel.id, buff_cb)
        message = await ctx.send(embed=embed, view=view)
        await view.iniciar(message)

async def setup(bot):
    await bot.add_cog(Corte(bot))