import json
import os

ARQUIVO_DB = "database.json"

def carregar_dados():
    if not os.path.exists(ARQUIVO_DB):
        return {}
    with open(ARQUIVO_DB, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_dados(dados):
    with open(ARQUIVO_DB, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def obter_jogador(user_id):
    dados = carregar_dados()
    return dados.get(str(user_id), {
        "maestria_rec": 5,
        "maestria_rec_saque": 5,
        "maestria_levantamento": 5,
        "maestria_saque": 5,
        "maestria_corte": 5,
        "maestria_bloqueio": 5
    })

def atualizar_jogador(user_id, chave, valor):
    dados = carregar_dados()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = {
            "maestria_rec": 5,
            "maestria_rec_saque": 5,
            "maestria_levantamento": 5,
            "maestria_saque": 5,
            "maestria_corte": 5,
            "maestria_bloqueio": 5
        }
    dados[uid][chave] = valor
    salvar_dados(dados)