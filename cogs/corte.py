import discord
from discord.ext import commands
import time
import random
import estado
from database import obter_jogador

# --- IMAGEM DO PAINEL DE CORTE ---
IMAGEM_CORTE = "https://i.postimg.cc/G3W0TRrm/ezgif-com-video-to-gif-converter-(6).gif" 

# --- DICIONÁRIO DE TEMPOS DO LEVANTAMENTO ---
TEMPOS_REACAO = {
    "Third": "20s",
    "Second": "15s",
    "First": "10s",
    "High": "5s",
    "Minus": "2s"
}

class BotoesForcaCorte(discord.ui.View):
    def __init__(self, qualidade_lev, tempo_reacao, buff_bloqueio, maestria_jogador):
        super().__init__(timeout=10.0)
        self.qualidade_lev = qualidade_lev
        self.tempo_reacao = tempo_reacao
        self.buff_bloqueio = buff_bloqueio
        self.maestria_jogador = maestria_jogador

    @discord.ui.button(label="Baixa", emoji="🕊️", style=discord.ButtonStyle.secondary)
    async def botao_baixa(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_corte(interaction, "Baixa", -3, 1.0)

    @discord.ui.button(label="Média", emoji="🟡", style=discord.ButtonStyle.primary)
    async def botao_media(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_corte(interaction, "Média", 0, 1.0)

    @discord.ui.button(label="Alta", emoji="💥", style=discord.ButtonStyle.danger)
    async def botao_alta(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.executar_corte(interaction, "Alta", 2, 1.0)

    @discord.ui.button(label="Máxima", emoji="💣", style=discord.ButtonStyle.danger)
    async def botao_maxima(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Chance de acerto de 50%
        if random.random() <= 0.50:
            await self.executar_corte(interaction, "Máxima", 4, 1.0)
        else:
            # Errou o corte (a bola foi pra fora)
            embed = discord.Embed(
                title="⭑₊˚꒰ ✂️  ꒱﹕ Você executou um corte Máximo!",
                description=(
                    f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, você tentou cravar a bola no chão com a força máxima, mas **ERROU**! A bola foi para fora e o ponto é do adversário.\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.dark_red()
            )
            await interaction.response.edit_message(embed=embed, view=None)

    async def executar_corte(self, interaction, nome_forca, buff_forca, multiplicador):
        # 1. Calcula o dado do jogador
        dado_puro = random.randint(1, 10)
        buff_total_jogador = self.maestria_jogador + buff_forca
        valor_final_corte = dado_puro + buff_total_jogador
        
        # 2. Verifica se o corte foi perfeito para o bônus aleatório (+0 a +4)
        bonus_perfeito = 0
        if valor_final_corte >= 15: # Supondo que 15+ seja perfeito
            bonus_perfeito = random.randint(0, 4)
            valor_final_corte += bonus_perfeito

        # 3. Define a qualidade do corte
        if valor_final_corte <= 5:
            qualidade_corte = "ruim"
            cor_corte = discord.Color.dark_red()
        elif valor_final_corte <= 10:
            qualidade_corte = "normal"
            cor_corte = discord.Color.light_grey()
        elif valor_final_corte <= 14:
            qualidade_corte = "boa"
            cor_corte = discord.Color.green()
        else:
            qualidade_corte = "perfeita"
            cor_corte = discord.Color.gold()

        # 4. Monta o texto dinâmico baseado na qualidade do levantamento
        if self.qualidade_lev == "ruim":
            texto_trajetoria = "Você observa o levantamento vindo na sua direção, mas a trajetória está péssima e difícil de acertar."
        elif self.qualidade_lev == "normal":
            texto_trajetoria = "Você observa o levantamento vindo na sua direção com uma trajetória mediana."
        elif self.qualidade_lev == "boa":
            texto_trajetoria = "Você observa o levantamento vindo na sua direção com uma trajetória precisa."
        else: # perfeita
            texto_trajetoria = "Você observa o levantamento vindo na sua direção com uma trajetória cirúrgica, perfeita para o ataque."

        # 5. Monta o texto adaptativo do resultado
        texto_principal = (
            f"⭑₊˚𖦹﹕ㅤ{interaction.user.mention}, {texto_trajetoria} O seu corte de força **{nome_forca}** resultou um dado de **{valor_final_corte}**! "
        )

        if qualidade_corte == "ruim":
            texto_principal += "Você conseguiu mirar mal, quase errando a bola. "
        elif qualidade_corte == "normal":
            texto_principal += "Você mirou onde dava, sem muito destaque. "
        elif qualidade_corte == "boa":
            texto_principal += "Você mirou muito bem, encaixando um corte forte. "
        else:
            texto_principal += "Você mirou perfeitamente, um corte cirúrgico! "
            texto_principal += f"Devido à qualidade perfeita, você recebeu um bônus extra de **+{bonus_perfeito}** no corte. "

        texto_principal += (
            f"\n\nO bloqueio adversário tinha um buff de **{self.buff_bloqueio}** e você tinha um buff de força de **{buff_forca}** (mais {self.maestria_jogador} de maestria).\n\n"
            "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``\n\n"
            "⭑₊˚ 🎲﹕ __**Dados**__\n\n"
            f"> ꒰ 🎰 ꒱ - __``Puro:``__ {dado_puro}\n"
            f"> ꒰ 🌟 ꒱ - __``Buffs:``__ {buff_total_jogador}\n"
            f"> ꒰ 🎲 ꒱ - __``Dado tentado:``__ 1d10+{buff_total_jogador}\n"
            f"> ꒰ 🍀 ꒱ - __``Valor final:``__ {valor_final_corte}\n"
            f"> ꒰ 💬 ꒱ - __``Observação:``__ O bloqueio tem até ``{self.tempo_reacao}`` para reagir ao seu corte\n\n"
            "``•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•``"
        )

        embed = discord.Embed(
            title=f"⭑₊˚꒰ ✂️  ꒱﹕ Você executou um corte {qualidade_corte} em {self.qualidade_lev}!",
            description=texto_principal,
            color=cor_corte
        )
        
        await interaction.response.edit_message(embed=embed, view=None)


class Corte(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="c")
    async def cortar(self, ctx):
        if ctx.author.id not in estado.TIMING_CORTE:
            await ctx.reply("❌ Você não pode cortar sem um levantamento ativo!")
            return

        dados_levantamento = estado.TIMING_CORTE[ctx.author.id]
        tempo_que_foi_levantado = dados_levantamento["timestamp"]
        janela_ideal = dados_levantamento["janela_ideal"]
        
        tempo_passado = time.time() - tempo_que_foi_levantado
        margem_erro = 1.0
        tempo_minimo = janela_ideal - margem_erro
        tempo_maximo = janela_ideal + margem_erro

        if tempo_passado < tempo_minimo:
            await ctx.reply(f"❌ **Muito rápido!** Você cortou em {tempo_passado:.1f}s. O bloqueio te pegou de surpresa.")
            del estado.TIMING_CORTE[ctx.author.id] 
            return
        elif tempo_passado > tempo_maximo:
            await ctx.reply(f"❌ **Muito lento!** Você cortou em {tempo_passado:.1f}s. A bola já caiu no chão.")
            del estado.TIMING_CORTE[ctx.author.id] 
            return

        # --- ACERTOU O TIMING ---
        qualidade_lev = dados_levantamento["qualidade"]
        tempo_reacao = dados_levantamento["tempo_reacao"]
        buff_bloqueio = dados_levantamento["buff_bloqueio"]
        
        del estado.TIMING_CORTE[ctx.author.id]
        estado.CORTE_ATIVO[ctx.author.id] = True

        # Busca a maestria de corte no banco de dados
        jogador = obter_jogador(ctx.author.id)
        maestria_corte = jogador.get("maestria_corte", 5)

        embed = discord.Embed(
            title="⭑₊˚꒰✂️ ꒱﹕ Você prepara um corte de nível [X]!",
            description=(
                f"⭑₊˚𖦹﹕ㅤ{ctx.author.mention}, Você observa o levantamento vindo na sua direção com uma trajetória **{qualidade_lev}** — com quanta força você pretende acertar essa bola? Você tem apenas ``10 segundos`` para escolher!\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 📌﹕ __**Botões**__\n\n"
                "> ꒰🕊️ ꒱ - __**Baixa:**__ Você contém sua força, conferindo um debuff de -3.\n"
                "> ꒰🟡 ꒱ - __**Média:**__ Equilíbrio perfeito, difícil errar.\n"
                "> ꒰💥 ꒱ - __**Alta:**__ Acerta com força sem exagerar, +2 de buff.\n"
                "> ꒰💣 ꒱ - __**Máxima:**__ Cravar a bola no chão! 50% de chance de acertar, +4 de buff.\n\n"
                "``•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•``\n\n"
                "⭑₊˚ 🎲﹕ __**Aviso de Tempo**__\n\n"
                "> ꒰💬꒱ - __``Observação:``__ Se você não escolher a força do seu corte em até ``10 segundos``, será adicionado um ponto para o time adversário!"
            ),
            color=discord.Color.blue()
        )
        embed.set_image(url=IMAGEM_CORTE)
        
        view = BotoesForcaCorte(qualidade_lev, tempo_reacao, buff_bloqueio, maestria_corte)
        await ctx.send(embed=embed, view=view)

async def setup(bot):
    await bot.add_cog(Corte(bot))