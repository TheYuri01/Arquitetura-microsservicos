import re
from models import db, Consulta
import pets_helper
import veterinarios_helper
import tutores_helper
from integracao import ErroIntegracao


class ErroRegra(Exception):
    def __init__(self, mensagem, status=400):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def listar():
    return [c.to_dict() for c in Consulta.query.order_by(Consulta.id).all()]


def obter(consulta_id):
    c = db.session.get(Consulta, consulta_id)
    if not c:
        raise ErroRegra("Consulta não encontrada", 404)
    return c


def criar(dados):
    """Cadastra a consulta integrando com os outros serviços.

    INTEGRAÇÃO 2 (GET): busca o pet e valida se está ativo (e descobre o tutor).
    INTEGRAÇÃO 3 (GET): busca o veterinário e valida se está ativo.
    INTEGRAÇÃO 4 (PATCH): soma o valor da consulta à dívida do tutor.
    Se a alteração falhar, a consulta salva é desfeita (rollback / compensação).
    """
    pet_id = dados.get("pet_id")
    vet_id = dados.get("veterinario_id")
    data = (dados.get("data") or "").strip()
    try:
        valor = float(dados.get("valor"))
    except (TypeError, ValueError):
        raise ErroRegra("O campo 'valor' é obrigatório e deve ser numérico")
    if not isinstance(pet_id, int) or not isinstance(vet_id, int):
        raise ErroRegra("Os campos 'pet_id' e 'veterinario_id' são obrigatórios (inteiros)")
    if valor <= 0:
        raise ErroRegra("O 'valor' da consulta deve ser maior que zero")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data):
        raise ErroRegra("O campo 'data' deve estar no formato AAAA-MM-DD")

    # --- buscas (GET) ---
    pet = pets_helper.buscar_pet(pet_id)
    if not pet.get("ativo"):
        raise ErroRegra("O pet está inativo e não pode ser atendido", 409)
    vet = veterinarios_helper.buscar_veterinario(vet_id)
    if not vet.get("ativo"):
        raise ErroRegra("O veterinário está inativo e não pode atender", 409)

    # --- salva localmente (ainda sem commit) ---
    c = Consulta(pet_id=pet_id, tutor_id=pet["tutor_id"], veterinario_id=vet_id,
                 data=data, motivo=dados.get("motivo"), valor=valor)
    db.session.add(c)
    db.session.flush()

    # --- alteração em outro serviço (PATCH) ---
    try:
        tutores_helper.ajustar_divida(c.tutor_id, valor)
    except ErroIntegracao:
        db.session.rollback()  # desfaz o que foi salvo
        print("!!! [consultas] falha ao lançar dívida: consulta desfeita (rollback)", flush=True)
        raise
    db.session.commit()
    return c


def cancelar(consulta_id):
    """Cancela a consulta e abate a dívida no tutor (com novas tentativas)."""
    c = obter(consulta_id)
    if c.status == "cancelada":
        raise ErroRegra("A consulta já está cancelada", 409)
    tutores_helper.ajustar_divida(c.tutor_id, -c.valor, tentativas=3)
    c.status = "cancelada"
    db.session.commit()
    return c


def popular_exemplo():
    pass  # as consultas dependem dos outros serviços; crie pelo testes.http
