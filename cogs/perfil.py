import discord
from discord.ext import commands

DADOS_JOGADORES = {
    757274867040124950: {
        "ficha": {
            "nome": "Nika.", "genero": "Masculino", "idade": "16 anos",
            "preferencia": "Feminino", "altura": "1.98 metros", "escola": "Date Tech",
            "posicao": "Central", "estilo": "Muralha de ferro", "mao": "Esquerda"
        },
        "atributos": {
            "forca": 100, "velocidade": 100, "tecnica": 0,
            "precisao": 0, "impulsao": 100, "folego": 0, "leitura": 0
        },
        "maestrias": {
            "corte": {"nivel": 0, "exp": 0, "max": 1000},
            "saque": {"nivel": 2, "exp": 0, "max": 2000},
            "bloqueio": {"nivel": 0, "exp": 0, "max": 1000},
            "rec": {"nivel": 1, "exp": 500, "max": 1000},
            "rec_saque": {"nivel": 0, "exp": 0, "max": 1000},
            "levantamento": {"nivel": 0, "exp": 0, "max": 1000}
        },
        "status": {
            "pontos_atributos": 1524,
            "pontos_distribuir": 300
        }
    }
}


def criar_barra(exp_atual, exp_max, cor_emoji):
    if exp_atual > exp_max:
        exp_atual = exp_max
    total_blocos = 10
    if exp_max == 0:
        return "⬛" * 10
    preenchidos = int((exp_atual / exp_max) * total_blocos)
    vazios = total_blocos - preenchidos
    return f"{cor_emoji * preenchidos}" + "⬛" * vazios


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
        dados = DADOS_JOGADORES.get(self.user_id, None)
        if not dados:
            return discord.Embed(title="Sem dados", description="Este usuário ainda não tem ficha.")

        if pagina == "home":
            embed = discord.Embed(
                title=f"⭑₊˚꒰✍️꒱﹕Perfil de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕Aqui estão todas as informações de {user.mention} . Abaixo vocês poderão apertar os botões para visualizar cada informação sobre RP ou dentro do bot.\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/wBdF2N49/home.jpg")

        elif pagina == "ficha":
            f = dados["ficha"]
            embed = discord.Embed(
                title=f"⭑₊˚꒰📃 ꒱﹕Ficha de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕Informações do personagem de {user.mention} \n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📰   ﹕ **Informações**\n\n"
                    f"꒰🖋️꒱ - **Nome:** {f['nome']}.\n"
                    f"꒰✍️꒱ - **Gênero:** {f['genero']}.\n"
                    f"꒰🎂꒱ - **Idade:** {f['idade']}.\n"
                    f"꒰💖꒱ - **Preferência:** {f['preferencia']}.\n"
                    f"꒰📏꒱ - **Altura:** {f['altura']}.\n"
                    f"꒰🏫꒱ - **Escola:** {f['escola']}.\n"
                    f"꒰📍꒱ - **Posição:** {f['posicao']}.\n"
                    f"꒰🌟꒱ - **Estilo de jogo:** {f['estilo']}.\n"
                    f"꒰✋꒱ - **Mão dominante:** {f['mao']}.\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )

        elif pagina == "stats":
            a = dados["atributos"]
            s = dados["status"]
            embed = discord.Embed(
                title=f"⭑₊˚꒰📃 ꒱﹕Atributos de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕Aqui estão todos os atributos do personagem de {user.mention} \n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📊 ﹕ **Atributos**\n\n"
                    f"꒰💪꒱ - **Força:** {a['forca']}/100.\n"
                    f"꒰🏃‍♀️꒱ - **Velocidade:** {a['velocidade']}/100.\n"
                    f"꒰🧠꒱ - **Técnica:** {a['tecnica']}/100.\n"
                    f"꒰🎯꒱ - **Precisão:** {a['precisao']}/100.\n"
                    f"꒰🚀꒱ - **Impulsão:** {a['impulsao']}/100.\n"
                    f"꒰💨꒱ - **Fôlego:** {a['folego']}/100.\n"
                    f"꒰👁️ ꒱ - **Leitura:** {a['leitura']}/100.\n\n"
                    f"> ꒰📊꒱ - **Total de Atributos:** {s['pontos_atributos']}\n"
                    f"> ꒰⭐꒱ - **Pontos para Distribuir:** {s['pontos_distribuir']}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/DySRLhHF/16498692a6598b014d5829178d68c0c6-(1).jpg")

        elif pagina == "exp":
            m = dados["maestrias"]

            exp_total_geral = 0
            for fund, d in m.items():
                # Só soma níveis JÁ COMPLETOS (sem o nível atual)
                for nv_anterior in range(1, d["nivel"]):
                    exp_total_geral += (nv_anterior * 1000)
                exp_total_geral += d["exp"]

            embed = discord.Embed(
                title=f"୨୧꒰📃 ꒱﹕Maestrias de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕Aqui estão todos as maestrias dos fundamentos do personagem de {user.mention} \n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📊 ﹕ **Maestrias**\n\n"
                    f"> ꒰✂️ ꒱ - **Corte:** Nível {m['corte']['nivel']}\n"
                    f"> ⭑₊˚ ୨୧ {m['corte']['exp']}/{m['corte']['max']} {criar_barra(m['corte']['exp'], m['corte']['max'], '🟥')}\n\n"
                    f"> ꒰🏹  ꒱ - **Saque:** Nível {m['saque']['nivel']}\n"
                    f"> ⭑₊˚ ୨୧ {m['saque']['exp']}/{m['saque']['max']} {criar_barra(m['saque']['exp'], m['saque']['max'], '🟫')}\n\n"
                    f"> ꒰🛡️ ꒱ - **Bloqueio:** Nível {m['bloqueio']['nivel']}\n"
                    f"> ⭑₊˚ ୨୧ {m['bloqueio']['exp']}/{m['bloqueio']['max']} {criar_barra(m['bloqueio']['exp'], m['bloqueio']['max'], '🟦')}\n\n"
                    f"> ꒰👊 ꒱ - **Recepção:** Nível {m['rec']['nivel']}\n"
                    f"> ⭑₊˚ ୨୧ {m['rec']['exp']}/{m['rec']['max']} {criar_barra(m['rec']['exp'], m['rec']['max'], '🟨')}\n\n"
                    f"> ꒰🧤 ꒱ - **Rec. de Saque:** Nível {m['rec_saque']['nivel']}\n"
                    f"> ⭑₊˚ ୨୧ {m['rec_saque']['exp']}/{m['rec_saque']['max']} {criar_barra(m['rec_saque']['exp'], m['rec_saque']['max'], '🟪')}\n\n"
                    f"> ꒰👐 ꒱ - **Levantamento:** Nível {m['levantamento']['nivel']}\n"
                    f"> ⭑₊˚ ୨୧ {m['levantamento']['exp']}/{m['levantamento']['max']} {criar_barra(m['levantamento']['exp'], m['levantamento']['max'], '🟩')}\n\n"
                    f"> ꒰📊꒱ - **EXP Total:** {exp_total_geral}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/YqvTY7Zw/137b9ea8a0c81aca1f0ae34264319b7b.jpg")

        elif pagina == "distribuir":
            embed = discord.Embed(
                title=f"⭑₊˚꒰✍️꒱﹕Distribuir Pontos - {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕Selecione o atributo que deseja aumentar no menu abaixo.\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📊 ﹕ **Regras**\n\n"
                    "Você pode distribuir até 100 pontos por atributo, e no máximo 300 pontos no total.\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )

        elif pagina == "inventario":
            embed = discord.Embed(
                title=f"⭑₊˚꒰🎒꒱﹕Inventário de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕Aqui ficam seus rolls e dinheiro, {user.mention}.\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 🎒 ﹕ **Inventário**\n\n"
                    "꒰ 🪙 ꒱ - **Dinheiro:** Em breve.\n"
                    "꒰ 🎲 ꒱ - **Rolls:** Em breve.\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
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