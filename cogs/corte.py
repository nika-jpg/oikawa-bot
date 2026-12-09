import discord
from discord.ext import commands
import time
import random
import asyncio
import estado
from database import obter_jogador
from utils import COR_TIMEOUT, gerenciar_timer

IMAGEM_CORTE = "https://i.postimg.cc/G3W0TRrm/ezgif-com-video-to-gif-converter-(6).gif"

class BotoesForcaCorte(discord.ui.View):
    def __init__(self, qualidade_lev, tempo_reacao, buff_bloqueio, maestria_jogador, nome_combo, channel_id, buff_cb_cortador=0):
        super().__init__(timeout=None)
        self.qualidade_lev = qualidade_lev
        self.tempo_reacao = tempo_reacao
        self.buff_bloqueio = buff_bloqueio
        self.maestria_jogador = maestria_jogador
        self.nome_combo = nome_combo
        self.channel_id = channel_id
        self.buff_cb_cortador = buff_cb_cortador
        self._encerrada = False
        self.task_timer = None
        self.mensagem_original = None

    async def iniciar(self, mensagem):
        self.mensagem_original = mensagem
        embed_timeout = discord.Embed(
            title="⭑₊˚꒰ ✂️  ꒱﹕ Você pensou demais!",
            description=(
                "⭑₊˚𖦹﹕ㅤVocê fez toda a preparação do seu corte mas esqueceu de completar a ação, fica de lição e na proxima vez ve se lembra de terminar de cortar.\n\n"
                "꒰ 💬 ꒱ - Observação: Ponto do time adversário"
            ),
            color=COR_TIMEOUT
        )
        self.task_timer = asyncio.create_task(
            gerenciar_timer(self, mensagem, embed_timeout, 10.0)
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
        buff_total_jogador = self.maestria_jogador + buff_forca + self.buff_cb_cortador
        valor_final_corte = dado_puro + buff_total_jogador
        bonus_perfeito = 0
        if valor_final_corte >= 15:
            bonus_perfeito = random.randint(0, 4)
            valor_final_corte += bonus_perfeito

        if valor_final_corte <= 5:
            qualidade_corte, cor_corte = "ruim", discord.Color.dark_red()
            texto_mira = "Seu corte foi executado de maneira ruim, você quase não acertou a bola."
        elif valor_final_corte <= 10:
            qualidade_corte, cor_corte = "normal", discord.Color.light_grey()
            texto_mira = "Seu corte foi executado de maneira mediana, onde ainda tem muito espaço para melhorar."
        elif valor_final_corte <= 14:
            qualidade_corte, cor_corte = "boa", discord.Color.green()
            texto_mira = "Seu corte foi executado de maneira boa, encaixando uma bela pancada na bola."
        else:
            qualidade_corte, cor_corte = "perfeita", discord.Color.gold()
            texto_mira = f"Seu corte foi executado de forma impecável e você recebeu um bônus de +{bonus_perfeito} por isso!"

        texto_bonus = ""
        if buff_forca > 0: texto_bonus = f"Você recebeu um bônus de +{buff_forca} pela força {nome_forca}."
        elif buff_forca < 0: texto_bonus = f"Você foi penalizado em {buff_forca} pela força {nome_forca}."
        else: texto_bonus = "Você não recebeu bônus de força, mas pelo menos também não foi penalizado."

        texto_cb = f" ꒰ 🖐️ ꒱ - Bônus de CB (cortador): +{self.buff_cb_cortador}." if self.buff_cb_cortador else ""
        mapa_tempo = {"Minus": "Minus", "First": "primeiro tempo", "Second": "segundo tempo", "Third": "terceiro tempo", "High": "High"}
        tempo_nome = mapa_tempo.get(self.nome_combo, "tempo")

        embed = discord.Embed(
            title=f"⭑₊˚꒰ ✂️  ꒱﹕ Você executou um corte {qualidade_corte} no {tempo_nome}!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, O seu corte de força {nome_forca} resultou um dado de ``{valor_final_corte}``! {texto_mira} {texto_bonus}{texto_cb} "
                f"O bloqueio tem uma resistência de ``{self.buff_bloqueio}`` pontos.\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Dados\n\n"
                f"꒰ 🎰 ꒱ - Puro: {dado_puro}\n"
                f"꒰ 🌟 ꒱ - Buffs: {buff_total_jogador}\n"
                f"꒰ 🎲 ꒱ - Dado tentado: 1d10+{buff_total_jogador}\n"
                f"꒰ 🍀 ꒱ - Valor final: {valor_final_corte}\n"
                f"꒰ 💬 ꒱ - Observação: O bloqueio tem até ``{self.tempo_reacao}`` para reagir ao seu corte\n\n"
                "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•"
            ),
            color=cor_corte
        )
        await interaction.response.edit_message(embed=embed, view=None)
        match["buffs_cb"] = {"levantador": 0, "cortador": 0}
        match["corte_ativo"][interaction.user.id] = True


class Corte(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="c", aliases=["a", "spike", "corte", "cortar", "atacar"], case_insensitive=True)
    async def cortar(self, ctx):
        match = estado.get_match(ctx.channel.id)
        if ctx.author.id not in match["timing_corte"]:
            await ctx.reply("❌ Você não pode cortar sem um levantamento ativo!")
            return

        dados_levantamento = match["timing_corte"][ctx.author.id]
        tempo_que_foi_levantado = dados_levantamento["timestamp"]
        janela_ideal = dados_levantamento["janela_ideal"]

        tempo_passado = time.time() - tempo_que_foi_levantado
        margem_erro = 1.0
        tempo_minimo = janela_ideal - margem_erro
        tempo_maximo = janela_ideal + margem_erro

        if tempo_passado < tempo_minimo:
            await ctx.reply(f"❌ **Muito rápido!** Você cortou em {tempo_passado:.1f}s. O bloqueio te pegou de surpresa.")
            del match["timing_corte"][ctx.author.id]
            return
        elif tempo_passado > tempo_maximo:
            await ctx.reply(f"❌ **Muito lento!** Você cortou em {tempo_passado:.1f}s. A bola já caiu no chão.")
            del match["timing_corte"][ctx.author.id]
            return

        qualidade_lev = dados_levantamento["qualidade"]
        tempo_reacao = dados_levantamento["tempo_reacao"]
        buff_bloqueio = dados_levantamento["buff_bloqueio"]
        nome_combo = dados_levantamento.get("combo", "Second")
        del match["timing_corte"][ctx.author.id]

        jogador = obter_jogador(ctx.author.id)
        maestria_corte = jogador.get("maestria_corte", 5)
        buff_cb_cortador = match.get("buffs_cb", {}).get("cortador", 0)

        embed = discord.Embed(
            title="⭑₊˚꒰✂️ ꒱﹕ Você prepara um corte!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, Você observa o levantamento vindo na sua direção com uma trajetória {qualidade_lev} — com quanta força você pretende acertar essa bola? Você tem apenas ``10 segundos`` para escolher!\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 📌﹕ Botões\n\n"
                "꒰ 🕊️ ꒱ - Baixa: Você contém sua força ao máximo, dando quase que apenas um pequeno toque na bola; essa força confere um debuff natural de -3 no seu corte.\n"
                "꒰ 🟡 ꒱ - Média: A força média é o equilíbrio perfeito entre força e controle, sendo difícil errar com essa força.\n"
                "꒰ 💥 ꒱ - Alta: A bola vem na sua direção e você pretende acertar ela com força, mas sem exagerar para não perder o controle de onde ela vai, conferindo um buff de +2 no corte.\n"
                "꒰ 💣 ꒱ - Máxima: Você pretende cravar a bola no chão com tudo! Essa força tem apenas 50% de chance de acertar, mas confere um buff natural de +4 no seu corte.\n\n"
                "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                "⭑₊˚ 🎲﹕ Aviso de Tempo\n\n"
                "꒰ 💬 ꒱ - Observação: Se você não escolher a força do seu corte em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGEM_CORTE)

        view = BotoesForcaCorte(qualidade_lev, tempo_reacao, buff_bloqueio, maestria_corte, nome_combo, ctx.channel.id, buff_cb_cortador)
        message = await ctx.send(embed=embed, view=view)
        await view.iniciar(message)

async def setup(bot):
    await bot.add_cog(Corte(bot))