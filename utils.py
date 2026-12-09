import discord
import asyncio

COR_TIMEOUT = discord.Color.from_rgb(30, 30, 30)
COR_CB = discord.Color.from_rgb(150, 206, 235)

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