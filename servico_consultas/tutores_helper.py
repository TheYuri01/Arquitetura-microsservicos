import os
from integracao import chamar

URL = os.environ.get("TUTORES_URL", "http://127.0.0.1:5001")


def ajustar_divida(tutor_id, valor, tentativas=1):
    """PATCH no serviço de tutores: soma (valor > 0) ou abate (valor < 0) a dívida."""
    return chamar("consultas", "tutores", "PATCH", f"{URL}/api/tutores/{tutor_id}/divida",
                  json={"valor": valor}, timeout=5, tentativas=tentativas)
