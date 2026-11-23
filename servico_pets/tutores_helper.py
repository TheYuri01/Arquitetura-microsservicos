import os
from integracao import chamar

URL = os.environ.get("TUTORES_URL", "http://127.0.0.1:5001")


def buscar_tutor(tutor_id):
    """GET no serviço de tutores."""
    return chamar("pets", "tutores", "GET", f"{URL}/api/tutores/{tutor_id}", timeout=5, tentativas=2)
