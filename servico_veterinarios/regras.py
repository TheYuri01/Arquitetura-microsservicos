from models import db, Veterinario


class ErroRegra(Exception):
    def __init__(self, mensagem, status=400):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def listar():
    return [v.to_dict() for v in Veterinario.query.order_by(Veterinario.id).all()]


def obter(vet_id):
    v = db.session.get(Veterinario, vet_id)
    if not v:
        raise ErroRegra("Veterinário não encontrado", 404)
    return v


def criar(dados):
    nome = (dados.get("nome") or "").strip()
    crmv = (dados.get("crmv") or "").strip()
    if not nome or not crmv:
        raise ErroRegra("Os campos 'nome' e 'crmv' são obrigatórios")
    if Veterinario.query.filter_by(crmv=crmv).first():
        raise ErroRegra("Já existe veterinário com esse CRMV", 409)
    v = Veterinario(nome=nome, crmv=crmv, especialidade=dados.get("especialidade"))
    db.session.add(v)
    db.session.commit()
    return v


def atualizar(vet_id, dados):
    v = obter(vet_id)
    if "nome" in dados:
        nome = (dados["nome"] or "").strip()
        if not nome:
            raise ErroRegra("O campo 'nome' não pode ser vazio")
        v.nome = nome
    if "crmv" in dados:
        novo = (dados["crmv"] or "").strip()
        outro = Veterinario.query.filter_by(crmv=novo).first()
        if not novo or (outro and outro.id != v.id):
            raise ErroRegra("CRMV inválido ou já cadastrado", 409)
        v.crmv = novo
    if "especialidade" in dados:
        v.especialidade = dados["especialidade"]
    if "ativo" in dados:
        v.ativo = bool(dados["ativo"])
    db.session.commit()
    return v


def remover(vet_id):
    v = obter(vet_id)
    db.session.delete(v)
    db.session.commit()


def popular_exemplo():
    if Veterinario.query.count() == 0:
        db.session.add_all([
            Veterinario(nome="Dr. Eduardo Martins", crmv="SC-1001", especialidade="Clínica geral"),
            Veterinario(nome="Dra. Fernanda Rocha", crmv="SC-1002", especialidade="Dermatologia"),
            Veterinario(nome="Dr. Gustavo Alves", crmv="SC-1003", especialidade="Ortopedia", ativo=False),
        ])
        db.session.commit()
