import json
import os
from datetime import datetime, timezone

ARQUIVO_LOG = os.getenv("ACTION_LOG_FILE", "action_logs.jsonl")


def registrar_acao(acao, dados):
    """Registra uma execução em um arquivo JSON Lines.

    Cada linha representa uma ação independente e pode ser consultada facilmente
    com cat, grep ou lido como JSON uma linha por vez.
    """
    registro = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "acao": acao,
        **dados,
    }

    try:
        diretorio = os.path.dirname(os.path.abspath(ARQUIVO_LOG))
        os.makedirs(diretorio, exist_ok=True)

        with open(ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
            arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
    except Exception:
        # Nunca deixa o log derrubar uma ação de jogo
        pass