import os
from integracao import chamar

URL = os.environ.get("PETS_URL", "http://127.0.0.1:5002")


def buscar_pet(pet_id):
    """GET no serviço de pets (versão simples, sem consultar o tutor)."""
    return chamar("consultas", "pets", "GET", f"{URL}/api/pets/{pet_id}?simples=1", timeout=5, tentativas=2)
