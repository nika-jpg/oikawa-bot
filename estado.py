# estado.py
import asyncio

# Estado por canal (partida)
# MATCHES[channel_id] = {
#   "rally": bool,
#   "chance_ball": bool,
#   "chance_ball_receber": bool,
#   "saque_atual": {"valor": int, "qualidade": str, "posicao": int},
#   "timing_corte": {user_id: {...}},
#   "corte_ativo": {user_id: bool},
#   "timer_saque": asyncio.Task | None,
# }
MATCHES = {}


def get_match(channel_id):
    if channel_id not in MATCHES:
        MATCHES[channel_id] = {
            "rally": False,
            "chance_ball": False,
            "chance_ball_receber": False,
            "saque_atual": None,
            "timing_corte": {},
            "corte_ativo": {},
            "timer_saque": None,
        }
    return MATCHES[channel_id]


# Compatibilidade com imports antigos (usar get_match nos cogs novos)
RALLY_ATIVO = {}
TIMER_SAQUE = None
TIMING_CORTE = {}
CORTE_ATIVO = {}
CHANCE_BALL = False
CHANCE_BALL_RECEBER = False