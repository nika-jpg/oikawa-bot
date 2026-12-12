import time

MATCHES = {}

_ESTADO_PADRAO = {
    "rally": False,
    "chance_ball": False,
    "chance_ball_receber": False,
    "saque_atual": None,
    "timing_corte": {},
    "corte_ativo": {},
    "timer_saque": None,
    "timer_levantamento": None,
    "timer_cb": None,
    "timer_cb_receber": None,
    "saque_token": None,
    "levantamento_token": None,
    "cb_token": None,
    "cb_receber_token": None,
    "buffs_cb": {"levantador": 0, "cortador": 0},
    "janela_levantamento": 10,
    "ultima_atividade": time.time(),
}


def get_match(channel_id):
    if channel_id not in MATCHES:
        MATCHES[channel_id] = {
            k: (v.copy() if isinstance(v, (dict, list)) else v)
            for k, v in _ESTADO_PADRAO.items()
        }
    MATCHES[channel_id]["ultima_atividade"] = time.time()
    return MATCHES[channel_id]


def resetar_match(channel_id):
    match = MATCHES.get(channel_id)
    if not match:
        return
    for chave_timer in ("timer_saque", "timer_levantamento", "timer_cb", "timer_cb_receber"):
        timer = match.get(chave_timer)
        if timer and not timer.done():
            timer.cancel()
        match[chave_timer] = None
    MATCHES[channel_id] = {
        k: (v.copy() if isinstance(v, (dict, list)) else v)
        for k, v in _ESTADO_PADRAO.items()
    }
    MATCHES[channel_id]["ultima_atividade"] = time.time()


def limpar_inativos(max_idade_segundos=3600 * 6):
    agora = time.time()
    removidos = []
    for cid, match in list(MATCHES.items()):
        if agora - match.get("ultima_atividade", agora) > max_idade_segundos:
            for chave_timer in ("timer_saque", "timer_levantamento", "timer_cb", "timer_cb_receber"):
                timer = match.get(chave_timer)
                if timer and not timer.done():
                    timer.cancel()
            del MATCHES[cid]
            removidos.append(cid)
    return removidos