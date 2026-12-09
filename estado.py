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
            "timer_levantamento": None,
            "timer_cb": None,
            "timer_cb_receber": None,
            "saque_token": None,
            "levantamento_token": None,
            "cb_token": None,
            "cb_receber_token": None,
            "buffs_cb": {"levantador": 0, "cortador": 0},
            "janela_levantamento": 10,
        }
    return MATCHES[channel_id]