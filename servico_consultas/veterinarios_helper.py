import os
from integracao import chamar

URL = os.environ.get("VETERINARIOS_URL", "http://127.0.0.1:5003")


def buscar_veterinario(vet_id):
    """GET no serviço de veterinários."""
    return chamar("consultas", "veterinarios", "GET", f"{URL}/api/veterinarios/{vet_id}", timeout=5, tentativas=2)
