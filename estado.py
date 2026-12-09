# estado.py
import asyncio

MATCHES = {}


def get_match(channel_id):
    if channel_id not in MATCHES:
        MATCHES[channel_id] = {
            "rally": False,                # recepção OK, levantador tem tempo pra d!l
            "chance_ball": False,          # CB ativa, alguém precisa d!r
            "chance_ball_receber": False,  # CB foi passada, outro time precisa d!r-s
            "saque_atual": None,           # {"valor","qualidade","posicao",...}
            "timing_corte": {},
            "corte_ativo": {},
            "timer_saque": None,           # timer de ace (20s)
            "timer_levantamento": None,    # timer silencioso pro d!l
            "timer_cb": None,              # timer de 10s pra d!r
            "timer_cb_receber": None,      # timer de 20s pra d!r-s (CB)
            "saque_token": None,
            "buffs_cb": {"levantador": 0, "cortador": 0},  # buffs especiais da CB
        }
    return MATCHES[channel_id]


# Compat (não usado nos cogs novos)
RALLY_ATIVO = {}
TIMER_SAQUE = None
TIMING_CORTE = {}
CORTE_ATIVO = {}
CHANCE_BALL = False
CHANCE_BALL_RECEBER = False