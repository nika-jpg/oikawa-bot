import discord
import asyncio

COR_TIMEOUT = discord.Color.from_rgb(30, 30, 30)
COR_CB = discord.Color.from_rgb(150, 206, 235)

SEPARADOR_PAINEIS = "•◦✦───•◦❪❝˚✧｡˚  🏐   ˚｡✧˚❞❫◦•───✦◦•"


def titulo_painel(emoji, titulo):
    """Formata o título no padrão visual dos painéis de escolha."""
    return f"**__⭑₊˚꒰{emoji}꒱﹕ {titulo}.__**"


def descricao_painel(introducao, secoes, rodape_titulo="Tempo de Reação", rodape=None):
    """Monta uma descrição consistente para painéis com botões de escolha."""
    partes = [f"> *_⭑₊˚𖦹﹕ㅤ{introducao}_*"]

    for nome_secao, opcoes in secoes:
        partes.append("")
        partes.append(f"``{SEPARADOR_PAINEIS}``")
        partes.append("")
        partes.append(f"**__⭑₊˚ 📌﹕ {nome_secao}__**")
        partes.append("")
        partes.extend(opcoes)

    partes.append("")
    partes.append(f"``{SEPARADOR_PAINEIS}``")
    partes.append("")
    partes.append(f"**__⭑₊˚ 🎲﹕ {rodape_titulo}__**")
    partes.append("")

    if rodape:
        partes.append(rodape)

    return "\n".join(partes)


async def gerenciar_timer(view, mensagem, embed_timeout, delay, ao_expirar=None):
    await asyncio.sleep(delay)
    if getattr(view, "_encerrada", False):
        return
    view._encerrada = True
    for child in view.children:
        child.disabled = True
    try:
        await mensagem.edit(embed=embed_timeout, view=view)
    except Exception:
        pass
    if ao_expirar:
        await ao_expirar()