import discord
import asyncio

COR_TIMEOUT = discord.Color.from_rgb(30, 30, 30)
COR_CB = discord.Color.from_rgb(150, 206, 235)

# Emoji do separador (troque pelo ID se for emoji de servidor)
EMOJI_VOLEI = "🏐"

SEPARADOR_PAINEIS = f"•◦✦───•◦❪❝˚✧｡˚ {EMOJI_VOLEI} ˚｡✧˚❞❫◦•───✦◦•"


def titulo_painel(emoji, titulo):
    """Título padrão dos painéis: **__⭑₊˚꒰:emoji:꒱﹕ Título.__**"""
    return f"**__⭑₊˚꒰{emoji}꒱﹕ {titulo}.__**"


def _formatar_opcao(emoji, label, descricao):
    """Formata uma opção no padrão **_꒰ :emoji: ꒱ - Label:_** *_descrição_*"""
    return f"**_꒰ {emoji} ꒱ - {label}:_** *_{descricao}_*"


def descricao_painel(introducao, secoes, rodape_titulo="Tempo de Reação", rodape=None):
    """Monta uma descrição consistente para painéis com botões de escolha.

    `secoes` pode vir em dois formatos:
      - Lista de (nome_secao, [opcoes_ja_formatadas])          (compatível)
      - Lista de (nome_secao, [(emoji, label, descricao), ...]) (recomendado)
    """
    partes = [f"> *_⭑₊˚𖦹﹕ㅤ{introducao}_*"]

    for nome_secao, opcoes in secoes:
        partes.append("")
        partes.append(f"``{SEPARADOR_PAINEIS}``")
        partes.append("")
        partes.append(f"**__⭑₊˚ 📌﹕ {nome_secao}__**")
        partes.append("")

        for opcao in opcoes:
            if isinstance(opcao, tuple) and len(opcao) == 3:
                emoji, label, descricao = opcao
                partes.append(_formatar_opcao(emoji, label, descricao))
            else:
                partes.append(opcao)

    partes.append("")
    partes.append(f"``{SEPARADOR_PAINEIS}``")
    partes.append("")
    partes.append(f"**__⭑₊˚ 🎲﹕ {rodape_titulo}__**")
    partes.append("")

    if rodape:
        if rodape.startswith("**_꒰"):
            partes.append(rodape)
        else:
            partes.append(f"**_꒰ 💬 ꒱ - Atenção:_** *_{rodape}_*")

    return "\n".join(partes)


async def gerenciar_timer(view, mensagem, embed_timeout, delay, ao_expirar=None):
    """Timer genérico para views. Desabilita botões, edita o embed e chama callback."""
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
    try:
        view.stop()
    except Exception:
        pass
    if ao_expirar:
        await ao_expirar()