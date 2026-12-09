import discord
from discord.ext import commands
from database import obter_jogador

def criar_barra(exp_atual, exp_max, cor_emoji):
    if exp_atual > exp_max: exp_atual = exp_max
    if exp_max == 0: return "⬛" * 10
    preenchidos = int((exp_atual / exp_max) * 10)
    vazios = 10 - preenchidos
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
        # Aqui você pode puxar os dados reais do database.py
        # jogador = obter_jogador(self.user_id)
        
        if pagina == "home":
            embed = discord.Embed(
                title=f"⭑₊˚꒰✍️꒱﹕Perfil de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕ㅤAqui estão todas as informações de {user.mention} . Abaixo vocês poderão apertar os botões para visualizar cada informação sobre RP ou dentro do bot.\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/wBdF2N49/home.jpg")

        elif pagina == "ficha":
            embed = discord.Embed(
                title=f"⭑₊˚꒰📃 ꒱﹕Ficha de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕ㅤInformações do personagem de {user.mention} \n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📰   ﹕ **Informações**\n\n"
                    "**꒰ 🖋️ ꒱ -** __``Nome:``__ *Nika.*\n"
                    "**꒰ ✍️ ꒱ -** __``Gênero:``__ *Masculino.*\n"
                    "**꒰ 🎂 ꒱ -** __``Idade:``__ *16 anos.*\n"
                    "**꒰ 💖 ꒱ -** __``Preferência:``__ *Feminino.*\n"
                    "**꒰ 📏 ꒱ -** __``Altura:``__ *1.98 metros.*\n"
                    "**꒰ 🏫 ꒱ -** __``Escola:``__ *Date Tech.*\n"
                    "**꒰ 📍 ꒱ -** __``Posição:``__ *Central.*\n"
                    "**꒰ 🌟 ꒱ -** __``Estilo:``__ *Muralha de ferro.*\n"
                    "**꒰ ✋ ꒱ -** __``Mão:``__ *Esquerda.*\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )

        elif pagina == "stats":
            embed = discord.Embed(
                title=f"⭑₊˚꒰📃 ꒱﹕Atributos de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕ㅤAqui estão todos os atributos do personagem de {user.mention} \n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📊 ﹕ **Atributos**\n\n"
                    "**꒰ 💪 ꒱ -** __``Força:``__ *100/100.*\n"
                    "**꒰ 🏃‍♀️ ꒱ -** __``Velocidade:``__ *100/100.*\n"
                    "**꒰ 🧠 ꒱ -** __``Técnica:``__ *0/100.*\n"
                    "**꒰ 🎯 ꒱ -** __``Precisão:``__ *0/100.*\n"
                    "**꒰ 🚀 ꒱ -** __``Impulsão:``__ *100/100.*\n"
                    "**꒰ 💨 ꒱ -** __``Fôlego:``__ *0/100.*\n"
                    "**꒰ 👁️ ꒱ -** __``Leitura:``__ *0/100.*\n\n"
                    "> **꒰ 📊 ꒱ -** __``Total:``__ *1524*\n"
                    "> **꒰ ⭐ ꒱ -** __``Pontos p/ Distribuir:``__ *300*\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    f"{obter_texto_botoes()}\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•"
                ),
                color=discord.Color.blue()
            )
            embed.set_image(url="https://i.postimg.cc/DySRLhHF/16498692a6598b014d5829178d68c0c6-(1).jpg")

         elif pagina == "exp":
            jogador = obter_jogador(self.user_id)
            
            # Puxa as maestrias do banco de dados
            m_corte = jogador.get("maestria_corte", 0)
            m_saque = jogador.get("maestria_saque", 0)
            m_bloqueio = jogador.get("maestria_bloqueio", 0)
            m_rec = jogador.get("maestria_rec", 0)
            m_rec_saque = jogador.get("maestria_rec_saque", 0)
            m_lev = jogador.get("maestria_levantamento", 0)
            
            # Cálculo do EXP total (exemplo simplificado para o seu caso)
            exp_total = (m_corte*1000) + (m_saque*1000) + (m_bloqueio*1000) + (m_rec*1000) + (m_rec_saque*1000) + (m_lev*1000)

            embed = discord.Embed(
                title=f"୨୧꒰📃 ꒱﹕Maestrias de {user.display_name} ୨୧",
                description=(
                    f"⭑₊˚𖦹﹕ㅤAqui estão todas as maestrias dos fundamentos do personagem de {user.mention} \n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📊 ﹕ **Maestrias**\n\n"
                    f"> **꒰ ✂️ ꒱ -** __``Corte:``__ *Nível {m_corte}*\n"
                    f"> ⭑₊˚ ୨୧ *{m_corte*1000}/{m_corte*1000}* {criar_barra(1, 1, '🟥')}\n\n"
                    f"> **꒰ 🏹 ꒱ -** __``Saque:``__ *Nível {m_saque}*\n"
                    f"> ⭑₊˚ ୨୧ *{m_saque*1000}/{m_saque*1000}* {criar_barra(1, 1, '🟫')}\n\n"
                    f"> **꒰ 🛡️ ꒱ -** __``Bloqueio:``__ *Nível {m_bloqueio}*\n"
                    f"> ⭑₊˚ ୨୧ *{m_bloqueio*1000}/{m_bloqueio*1000}* {criar_barra(1, 1, '🟦')}\n\n"
                    f"> **꒰ 👊 ꒱ -** __``Recepção:``__ *Nível {m_rec}*\n"
                    f"> ⭑₊˚ ୨୧ *{m_rec*1000}/{m_rec*1000}* {criar_barra(1, 1, '🟨')}\n\n"
                    f"> **꒰ 🧤 ꒱ -** __``Rec. Saque:``__ *Nível {m_rec_saque}*\n"
                    f"> ⭑₊˚ ୨୧ *{m_rec_saque*1000}/{m_rec_saque*1000}* {criar_barra(1, 1, '🟪')}\n\n"
                    f"> **꒰ 👐 ꒱ -** __``Levantamento:``__ *Nível {m_lev}*\n"
                    f"> ⭑₊˚ ୨୧ *{m_lev*1000}/{m_lev*1000}* {criar_barra(1, 1, '🟩')}\n\n"
                    f"> **꒰ 📊 ꒱ -** __``EXP Total:``__ *{exp_total}*\n\n"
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
                    f"⭑₊˚𖦹﹕ㅤSelecione o atributo que deseja aumentar no menu abaixo.\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 📊 ﹕ **Regras**\n\n"
                    "*Você pode distribuir até 100 pontos por atributo, e no máximo 300 pontos no total.*\n\n"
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
                    f"⭑₊˚𖦹﹕ㅤAqui ficam seus rolls e dinheiro, {user.mention}.\n\n"
                    "•◦✦────•◦❪❝˚✧｡˚  🏐  ˚｡✧˚❞❫◦•────✦◦•\n\n"
                    "⭑₊˚ 🎒 ﹕ **Inventário**\n\n"
                    "**꒰ 🪙 ꒱ -** __``Dinheiro:``__ *Em breve.*\n"
                    "**꒰ 🎲 ꒱ -** __``Rolls:``__ *Em breve.*\n\n"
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