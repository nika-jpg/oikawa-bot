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

def criar_jogador_padrao():
    return {
        "maestria_rec": {"nivel": 0, "exp": 0},
        "maestria_rec_saque": {"nivel": 0, "exp": 0},
        "maestria_levantamento": {"nivel": 0, "exp": 0},
        "maestria_saque": {"nivel": 0, "exp": 0},
        "maestria_corte": {"nivel": 0, "exp": 0},
        "maestria_bloqueio": {"nivel": 0, "exp": 0},
        "atributos": {
            "forca": 0, "velocidade": 0, "tecnica": 0, "precisao": 0,
            "impulsao": 0, "folego": 0, "leitura": 0
        },
        "pontos_distribuir": 0,
        "dinheiro": 0,
        "rolls": 0,
    }

def obter_jogador(user_id):
    dados = carregar_dados()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = criar_jogador_padrao()
        salvar_dados(dados)

    alterou = False
    for k, v in list(dados[uid].items()):
        if not isinstance(v, dict) and "maestria" in k:
            dados[uid][k] = {"nivel": v, "exp": 0}
            alterou = True

    padrao = criar_jogador_padrao()
    for chave, valor in padrao.items():
        if chave not in dados[uid]:
            dados[uid][chave] = valor
            alterou = True

    if alterou:
        salvar_dados(dados)
    return dados[uid]

def atualizar_jogador(user_id, chave, nivel, exp=0):
    dados = carregar_dados()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = criar_jogador_padrao()

    dados[uid][chave] = {"nivel": nivel, "exp": exp}
    salvar_dados(dados)

def adicionar_exp(user_id, chave, quantidade):
    """Adiciona EXP e sobe de nível se necessário.

    Retorna (nivel, exp, resultado) onde resultado é:
      - "subiu"   : subiu de nível
      - "travado" : já estava no nível máximo e não ganhou EXP
      - "ok"      : ganhou EXP sem subir
    """
    dados = carregar_dados()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = criar_jogador_padrao()

    dados_maestria = dados[uid][chave]
    nivel = dados_maestria["nivel"]
    exp = dados_maestria["exp"]

    if nivel >= 10:
        dados[uid][chave] = {"nivel": 10, "exp": 0}
        salvar_dados(dados)
        return 10, 0, "travado"

    exp += quantidade
    exp_max = 1000 + (nivel * 1000)
    resultado = "ok"

    while exp >= exp_max and nivel < 10:
        exp -= exp_max
        nivel += 1
        resultado = "subiu"
        exp_max = 1000 + (nivel * 1000)

    if nivel >= 10:
        nivel = 10
        exp = 0

    dados[uid][chave] = {"nivel": nivel, "exp": exp}
    salvar_dados(dados)
    return nivel, exp, resultado