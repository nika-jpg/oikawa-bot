import discord
from discord.ext import commands
from database import obter_jogador

def criar_barra(exp_atual, exp_max, cor_emoji):
    if exp_max == 0: return "⬛" * 10
    if exp_atual > exp_max: exp_atual = exp_max
    preenchidos = int((exp_atual / exp_max) * 10)
    vazios = 10 - preenchidos
    return f"{cor_emoji * preenchidos}" + "⬛" * vazios

def exp_max_nivel(nivel):
    return 1000 + (nivel * 1000)

def exp_total_acumulado(nivel):
    return sum(exp_max_nivel(n) for n in range(nivel))

def obter_texto_botoes():
    return (
        "⭑₊˚ 🖱️  ﹕ **Botões**\n"
        "꒰🏠 ꒱ - **Home:** Página inicial.\n"
        "꒰📄 ꒱ - **Ficha:** Informações sobre sua ficha.\n"
        "꒰📊 ꒱ - **Stats:** Os atributos e maestrias de cada fundamento do seu personagem.\n"
        "꒰🎒 ꒱ - **Inventário:** Onde fica seus rolls e dinheiro."
    )


class MenuPerfil(discord.ui.View):
    def __init__(self, user_id):
        super().__init__(timeout=None)
        self.user_id = user_id
        self.pagina_atual = "home"

    def obter_embed(self, pagina, user):
        jogador = obter_jogador(self.user_id)

        if pagina == "home":
            embed = discord.Embed(
                title=f"**__⭑₊˚꒰✍️꒱﹕ Perfil de {user.display_name} ୨୧.__**",
                description=(
                    f"> *_⭑₊˚𖦹﹕ㅤAqui estão todas as informações de {user.mention} . Abaixo vocês poderão apertar os botões para visualizar cada informação sobre RP ou dentro do bot._*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/wBdF2N49/home.jpg")

        elif pagina == "ficha":
            embed = discord.Embed(
                title=f"**__⭑₊˚꒰📃 ꒱﹕ Ficha de {user.display_name} ୨୧.__**",
                description=(
                    f"> *_⭑₊˚𖦹﹕ㅤInformações do personagem de {user.mention}_*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "**__⭑₊˚ 📰﹕ Informações__**\n\n"
                    "**_꒰ 🖋️ ꒱ - Nome:_** *_Nika._*\n"
                    "**_꒰ ✍️ ꒱ - Gênero:_** *_Masculino._*\n"
                    "**_꒰ 🎂 ꒱ - Idade:_** *_16 anos._*\n"
                    "**_꒰ 💖 ꒱ - Preferência:_** *_Feminino._*\n"
                    "**_꒰ 📏 ꒱ - Altura:_** *_1.98 metros._*\n"
                    "**_꒰ 🏫 ꒱ - Escola:_** *_Date Tech._*\n"
                    "**_꒰ 📍 ꒱ - Posição:_** *_Central._*\n"
                    "**_꒰ 🌟 ꒱ - Estilo:_** *_Muralha de ferro._*\n"
                    "**_꒰ ✋ ꒱ - Mão:_** *_Esquerda._*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.blue()
            )

        elif pagina == "stats":
            atrs = jogador.get("atributos", {})
            embed = discord.Embed(
                title=f"**__⭑₊˚꒰📃 ꒱﹕ Atributos de {user.display_name} ୨୧.__**",
                description=(
                    f"> *_⭑₊˚𖦹﹕ㅤAqui estão todos os atributos do personagem de {user.mention}_*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "**__⭑₊˚ 📊﹕ Atributos__**\n\n"
                    f"**_꒰ 💪 ꒱ - Força:_** *_{atrs.get('forca', 0)}/100_*\n"
                    f"**_꒰ 🏃‍♀️ ꒱ - Velocidade:_** *_{atrs.get('velocidade', 0)}/100_*\n"
                    f"**_꒰ 🧠 ꒱ - Técnica:_** *_{atrs.get('tecnica', 0)}/100_*\n"
                    f"**_꒰ 🎯 ꒱ - Precisão:_** *_{atrs.get('precisao', 0)}/100_*\n"
                    f"**_꒰ 🚀 ꒱ - Impulsão:_** *_{atrs.get('impulsao', 0)}/100_*\n"
                    f"**_꒰ 💨 ꒱ - Fôlego:_** *_{atrs.get('folego', 0)}/100_*\n"
                    f"**_꒰ 👁️ ꒱ - Leitura:_** *_{atrs.get('leitura', 0)}/100_*\n\n"
                    f"> **_꒰ ⭐ ꒱ - Pontos p/ Distribuir:_** *_{jogador.get('pontos_distribuir', 0)}_*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/DySRLhHF/16498692a6598b014d5829178d68c0c6-(1).jpg")

        elif pagina == "exp":
            def pegar_dado(chave):
                d = jogador.get(chave, {"nivel": 0, "exp": 0})
                return d["nivel"], d["exp"]

            n_corte, e_corte = pegar_dado("maestria_corte")
            n_saque, e_saque = pegar_dado("maestria_saque")
            n_bloq, e_bloq = pegar_dado("maestria_bloqueio")
            n_rec, e_rec = pegar_dado("maestria_rec")
            n_recs, e_recs = pegar_dado("maestria_rec_saque")
            n_lev, e_lev = pegar_dado("maestria_levantamento")

            exp_total_geral = (
                exp_total_acumulado(n_corte) + e_corte +
                exp_total_acumulado(n_saque) + e_saque +
                exp_total_acumulado(n_bloq) + e_bloq +
                exp_total_acumulado(n_rec) + e_rec +
                exp_total_acumulado(n_recs) + e_recs +
                exp_total_acumulado(n_lev) + e_lev
            )

            embed = discord.Embed(
                title=f"**__୨୧꒰📃 ꒱﹕ Maestrias de {user.display_name} ୨୧.__**",
                description=(
                    f"> *_⭑₊˚𖦹﹕ㅤAqui estão todas as maestrias dos fundamentos do personagem de {user.mention}_*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "**__⭑₊˚ 📊﹕ Maestrias__**\n\n"
                    f"> **_꒰ ✂️ ꒱ - Corte:_** *Nível {n_corte}*\n"
                    f"> _⭑₊˚ ୨୧ {e_corte}/{exp_max_nivel(n_corte)}_ {criar_barra(e_corte, exp_max_nivel(n_corte), '🟥')}\n\n"
                    f"> **_꒰ 🏹 ꒱ - Saque:_** *Nível {n_saque}*\n"
                    f"> _⭑₊˚ ୨୧ {e_saque}/{exp_max_nivel(n_saque)}_ {criar_barra(e_saque, exp_max_nivel(n_saque), '🟫')}\n\n"
                    f"> **_꒰ 🛡️ ꒱ - Bloqueio:_** *Nível {n_bloq}*\n"
                    f"> _⭑₊˚ ୨୧ {e_bloq}/{exp_max_nivel(n_bloq)}_ {criar_barra(e_bloq, exp_max_nivel(n_bloq), '🟦')}\n\n"
                    f"> **_꒰ 👊 ꒱ - Recepção:_** *Nível {n_rec}*\n"
                    f"> _⭑₊˚ ୨୧ {e_rec}/{exp_max_nivel(n_rec)}_ {criar_barra(e_rec, exp_max_nivel(n_rec), '🟨')}\n\n"
                    f"> **_꒰ 🧤 ꒱ - Rec. Saque:_** *Nível {n_recs}*\n"
                    f"> _⭑₊˚ ୨୧ {e_recs}/{exp_max_nivel(n_recs)}_ {criar_barra(e_recs, exp_max_nivel(n_recs), '🟪')}\n\n"
                    f"> **_꒰ 👐 ꒱ - Levantamento:_** *Nível {n_lev}*\n"
                    f"> _⭑₊˚ ୨୧ {e_lev}/{exp_max_nivel(n_lev)}_ {criar_barra(e_lev, exp_max_nivel(n_lev), '🟩')}\n\n"
                    f"> **_꒰ 📊 ꒱ - EXP Total:_** *{exp_total_geral}*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/YqvTY7Zw/137b9ea8a0c81aca1f0ae34264319b7b.jpg")

        elif pagina == "distribuir":
            embed = discord.Embed(
                title=f"**__⭑₊˚꒰✍️꒱﹕ Distribuir Pontos - {user.display_name} ୨୧.__**",
                description=(
                    f"> *_⭑₊˚𖦹﹕ㅤSelecione o atributo que deseja aumentar no menu abaixo._*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "**__⭑₊˚ 📊﹕ Regras__**\n\n"
                    "*Você pode distribuir até 100 pontos por atributo, e no máximo 300 pontos no total.*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.blue()
            )

        elif pagina == "inventario":
            embed = discord.Embed(
                title=f"**__⭑₊˚꒰🎒꒱﹕ Inventário de {user.display_name} ୨୧.__**",
                description=(
                    f"> *_⭑₊˚𖦹﹕ㅤAqui ficam seus rolls e dinheiro, {user.mention}._*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    "**__⭑₊˚ 🎒﹕ Inventário__**\n\n"
                    f"**_꒰ 🪙 ꒱ - Dinheiro:_** *_{jogador.get('dinheiro', 0)}_*\n"
                    f"**_꒰ 🎲 ꒱ - Rolls:_** *_{jogador.get('rolls', 0)}_*\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "``•◦✦───•◦❪❝˚✧｡˚ 🏐 ˚｡✧˚❞❫◦•───✦◦•``"
                ),
                color=discord.Color.blue()
            )
        return embed

    def atualizar_botoes(self, pagina):
        self.clear_items()
        self.pagina_atual = pagina

        b_home = discord.ui.Button(emoji="🏠", style=discord.ButtonStyle.success if pagina == "home" else discord.ButtonStyle.secondary, disabled=(pagina == "home"))
        b_ficha = discord.ui.Button(emoji="📄", style=discord.ButtonStyle.success if pagina == "ficha" else discord.ButtonStyle.secondary, disabled=(pagina == "ficha"))
        b_stats = discord.ui.Button(emoji="📊", style=discord.ButtonStyle.success if pagina == "stats" else discord.ButtonStyle.secondary, disabled=(pagina == "stats"))
        b_inv = discord.ui.Button(emoji="🎒", style=discord.ButtonStyle.success if pagina == "inventario" else discord.ButtonStyle.secondary, disabled=(pagina == "inventario"))

        b_home.callback = self.ir_para_home
        b_ficha.callback = self.ir_para_ficha
        b_stats.callback = self.ir_para_stats
        b_inv.callback = self.ir_para_inventario

        self.add_item(b_home)
        self.add_item(b_ficha)
        self.add_item(b_stats)
        self.add_item(b_inv)

        if pagina == "stats":
            b_exp = discord.ui.Button(label="EXP", emoji="🌟", style=discord.ButtonStyle.primary)
            b_dist = discord.ui.Button(label="Distribuir", emoji="📦", style=discord.ButtonStyle.secondary)
            b_exp.callback = self.ir_para_exp
            b_dist.callback = self.ir_para_distribuir
            self.add_item(b_exp)
            self.add_item(b_dist)

        elif pagina in ["exp", "distribuir"]:
            b_voltar = discord.ui.Button(emoji="🔙", style=discord.ButtonStyle.danger)
            b_voltar.callback = self.ir_para_stats
            self.add_item(b_voltar)

    async def ir_para_home(self, interaction: discord.Interaction):
        self.atualizar_botoes("home")
        await interaction.response.edit_message(embed=self.obter_embed("home", interaction.user), view=self)

    async def ir_para_ficha(self, interaction: discord.Interaction):
        self.atualizar_botoes("ficha")
        await interaction.response.edit_message(embed=self.obter_embed("ficha", interaction.user), view=self)

    async def ir_para_stats(self, interaction: discord.Interaction):
        self.atualizar_botoes("stats")
        await interaction.response.edit_message(embed=self.obter_embed("stats", interaction.user), view=self)

    async def ir_para_exp(self, interaction: discord.Interaction):
        self.atualizar_botoes("exp")
        await interaction.response.edit_message(embed=self.obter_embed("exp", interaction.user), view=self)

    async def ir_para_distribuir(self, interaction: discord.Interaction):
        self.atualizar_botoes("distribuir")
        await interaction.response.edit_message(embed=self.obter_embed("distribuir", interaction.user), view=self)

    async def ir_para_inventario(self, interaction: discord.Interaction):
        self.atualizar_botoes("inventario")
        await interaction.response.edit_message(embed=self.obter_embed("inventario", interaction.user), view=self)


class Perfil(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="p")
    async def perfil(self, ctx):
        view = MenuPerfil(ctx.author.id)
        view.atualizar_botoes("home")
        await ctx.send(embed=view.obter_embed("home", ctx.author), view=view)


async def setup(bot):
    await bot.add_cog(Perfil(bot))