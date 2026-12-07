import discord
from discord.ext import commands
import time
import random
import estado

# --- IMAGENS DO PAINEL DE CORTE ---
IMAGEM_CORTE = "https://i.postimg.cc/G3W0TRrm/ezgif-com-video-to-gif-converter-(6).gif" # Usei uma imagem genérica, troque depois se quiser

class BotoesForcaCorte(discord.ui.View):
    def __init__(self, qualidade_lev):
        super().__init__(timeout=10.0)
        self.qualidade_lev = qualidade_lev

    @discord.ui.button(label="Baixa", emoji="🕊️", style=discord.ButtonStyle.secondary)
    async def botao_baixa(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Debuff de -3
        await interaction.response.send_message(f"Você escolheu **Baixa**! (Debuff de -3 no corte). Ação a ser implementada.", ephemeral=True)

    @discord.ui.button(label="Média", emoji="🟡", style=discord.ButtonStyle.primary)
    async def botao_media(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message(f"Você escolheu **Média**! (Equilíbrio perfeito). Ação a ser implementada.", ephemeral=True)

    @discord.ui.button(label="Alta", emoji="💥", style=discord.ButtonStyle.danger)
    async def botao_alta(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Buff de +2
        await interaction.response.send_message(f"Você escolheu **Alta**! (Buff de +2 no corte). Ação a ser implementada.", ephemeral=True)

    @discord.ui.button(label="Máxima", emoji="💣", style=discord.ButtonStyle.danger)
    async def botao_maxima(self, interaction: discord.Interaction, button: discord.ui.Button):
        # 50% de acerto, +4 de buff
        if random.random() <= 0.50:
            await interaction.response.send_message(f"Você escolheu **Máxima** e **ACERTOU**! (Buff de +4 no corte). Ação a ser implementada.", ephemeral=True)
        else:
            await interaction.response.send_message(f"Você escolheu **Máxima** e **ERROU**! A bola foi pra fora.", ephemeral=True)


class Corte(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="c")
    async def cortar(self, ctx):
        # 1. Verifica se alguém levantou (se existe um timing pendente)
        if ctx.author.id not in estado.TIMING_CORTE:
            await ctx.reply("❌ Você não pode cortar sem um levantamento ativo!")
            return

        # 2. Pega os dados do levantamento
        dados_levantamento = estado.TIMING_CORTE[ctx.author.id]
        tempo_que_foi_levantado = dados_levantamento["timestamp"]
        janela_ideal = dados_levantamento["janela_ideal"]
        
        # 3. Calcula quanto tempo se passou
        tempo_passado = time.time() - tempo_que_foi_levantado
        
        # Margem de erro para o tempo (ex: se a janela é 4.5s, aceita de 3.5s a 5.5s)
        margem_erro = 1.0
        
        tempo_minimo = janela_ideal - margem_erro
        tempo_maximo = janela_ideal + margem_erro

        if tempo_passado < tempo_minimo:
            await ctx.reply(f"❌ **Muito rápido!** Você cortou em {tempo_passado:.1f}s. O bloqueio te pegou de surpresa.")
            del estado.TIMING_CORTE[ctx.author.id] # Limpa a ação
            return
        elif tempo_passado > tempo_maximo:
            await ctx.reply(f"❌ **Muito lento!** Você cortou em {tempo_passado:.1f}s. A bola já caiu no chão.")
            del estado.TIMING_CORTE[ctx.author.id] # Limpa a ação
            return

        # --- ACERTOU O TIMING ---
        # Salva a qualidade do levantamento no estado do jogador
        qualidade_lev = dados_levantamento["qualidade"]
        estado.CORTE_ATIVO[ctx.author.id] = qualidade_lev
        
        # Limpa o timing do levantamento, pois o corte já foi iniciado
        del estado.TIMING_CORTE[ctx.author.id]

        # 4. Monta o painel de força
        embed = discord.Embed(
            title="⭑₊˚꒰✂️ ꒱﹕ Você prepara um corte de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, Você observa o levantamento vindo na sua direção com uma trajetória **{qualidade_lev}** — com quanta força você pretende acertar essa bola? Você tem apenas ``10 segundos`` para escolher a força do seu corte!\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰🕊️ ꒱ - __**Baixa:**__ Você contém sua força ao máximo, dando quase que apenas um pequeno toque na bola; essa força confere um debuff natural de -3 no seu corte.\n"
                "> ꒰🟡 ꒱ - __**Média:**__ A força média é o equilíbrio perfeito entre força e controle, sendo difícil errar com essa força.\n"
                "> ꒰💥 ꒱ - __**Alta:**__ A bola vem na sua direção e você pretende acertar ela com força, mas sem exagerar para não perder o controle de onde ela vai, conferindo um buff de +2 no corte.\n"
                "> ꒰💣 ꒱ - __**Máxima:**__ Você pretende cravar a bola no chão com tudo! Essa força tem apenas 50% de chance de acertar, mas confere um buff natural de +4 no seu corte.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ O tempo está passando. Se você não escolher a força do seu corte em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGEM_CORTE)
        
        view = BotoesForcaCorte(qualidade_lev)
        await ctx.send(embed=embed, view=view)

async def setup(bot):
    await bot.add_cog(Corte(bot))