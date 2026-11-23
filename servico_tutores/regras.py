from models import db, Tutor


class ErroRegra(Exception):
    def __init__(self, mensagem, status=400):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def listar():
    return [t.to_dict() for t in Tutor.query.order_by(Tutor.id).all()]


def obter(tutor_id):
    t = db.session.get(Tutor, tutor_id)
    if not t:
        raise ErroRegra("Tutor não encontrado", 404)
    return t


def criar(dados):
    nome = (dados.get("nome") or "").strip()
    if not nome:
        raise ErroRegra("O campo 'nome' é obrigatório")
    t = Tutor(nome=nome, telefone=dados.get("telefone"), email=dados.get("email"))
    db.session.add(t)
    db.session.commit()
    return t


def atualizar(tutor_id, dados):
    t = obter(tutor_id)
    if "nome" in dados:
        nome = (dados["nome"] or "").strip()
        if not nome:
            raise ErroRegra("O campo 'nome' não pode ser vazio")
        t.nome = nome
    for campo in ("telefone", "email"):
        if campo in dados:
            setattr(t, campo, dados[campo])
    if "ativo" in dados:
        t.ativo = bool(dados["ativo"])
    db.session.commit()
    return t


def remover(tutor_id):
    t = obter(tutor_id)
    if t.divida > 0:
        raise ErroRegra("Não é possível remover um tutor com dívida em aberto", 409)
    db.session.delete(t)
    db.session.commit()


def ajustar_divida(tutor_id, dados):
    """Chamado pelo serviço de consultas. 'valor' positivo soma; negativo abate."""
    t = obter(tutor_id)
    try:
        valor = float(dados.get("valor"))
    except (TypeError, ValueError):
        raise ErroRegra("O campo 'valor' é obrigatório e deve ser numérico")
    if not t.ativo and valor > 0:
        raise ErroRegra("Tutor inativo: não é possível lançar nova dívida", 409)
    nova = round(t.divida + valor, 2)
    if nova < 0:
        raise ErroRegra("A dívida não pode ficar negativa", 400)
    t.divida = nova
    db.session.commit()
    return t


def popular_exemplo():
    if Tutor.query.count() == 0:
        db.session.add_all([
            Tutor(nome="Ana Souza", telefone="(48) 99999-0001", email="ana@exemplo.com"),
            Tutor(nome="Bruno Lima", telefone="(48) 99999-0002", email="bruno@exemplo.com"),
            Tutor(nome="Carla Dias", telefone="(48) 99999-0003", email="carla@exemplo.com", ativo=False),
        ])
        db.session.commit()
