from models import db, Pet
import tutores_helper


class ErroRegra(Exception):
    def __init__(self, mensagem, status=400):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def listar():
    return [p.to_dict() for p in Pet.query.order_by(Pet.id).all()]


def obter(pet_id):
    p = db.session.get(Pet, pet_id)
    if not p:
        raise ErroRegra("Pet não encontrado", 404)
    return p


def obter_com_tutor(pet_id):
    """INTEGRAÇÃO 1 (GET): ao consultar o pet, exibe os dados do tutor."""
    pet = obter(pet_id).to_dict()
    pet["tutor"] = tutores_helper.buscar_tutor(pet["tutor_id"])
    return pet


def _validar_tutor(tutor_id):
    if not isinstance(tutor_id, int):
        raise ErroRegra("O campo 'tutor_id' é obrigatório e deve ser inteiro")
    tutor = tutores_helper.buscar_tutor(tutor_id)  # erro claro se o serviço cair
    if not tutor.get("ativo"):
        raise ErroRegra("O tutor informado está inativo", 409)


def criar(dados):
    nome = (dados.get("nome") or "").strip()
    especie = (dados.get("especie") or "").strip()
    if not nome or not especie:
        raise ErroRegra("Os campos 'nome' e 'especie' são obrigatórios")
    _validar_tutor(dados.get("tutor_id"))
    p = Pet(nome=nome, especie=especie, raca=dados.get("raca"), tutor_id=dados["tutor_id"])
    db.session.add(p)
    db.session.commit()
    return p


def atualizar(pet_id, dados):
    p = obter(pet_id)
    if "nome" in dados:
        nome = (dados["nome"] or "").strip()
        if not nome:
            raise ErroRegra("O campo 'nome' não pode ser vazio")
        p.nome = nome
    for campo in ("especie", "raca"):
        if campo in dados:
            setattr(p, campo, dados[campo])
    if "tutor_id" in dados:
        _validar_tutor(dados["tutor_id"])
        p.tutor_id = dados["tutor_id"]
    if "ativo" in dados:
        p.ativo = bool(dados["ativo"])
    db.session.commit()
    return p


def remover(pet_id):
    p = obter(pet_id)
    db.session.delete(p)
    db.session.commit()


def popular_exemplo():
    if Pet.query.count() == 0:
        db.session.add_all([
            Pet(nome="Rex", especie="Cachorro", raca="Labrador", tutor_id=1),
            Pet(nome="Mimi", especie="Gato", raca="Siamês", tutor_id=1),
            Pet(nome="Thor", especie="Cachorro", raca="Bulldog", tutor_id=2),
            Pet(nome="Nina", especie="Coelho", raca=None, tutor_id=2, ativo=False),
        ])
        db.session.commit()
