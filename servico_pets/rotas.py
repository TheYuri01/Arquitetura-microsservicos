from flask import Blueprint, jsonify, request
import regras
from regras import ErroRegra
from integracao import ErroIntegracao

bp = Blueprint("pets", __name__)


@bp.errorhandler(ErroRegra)
def _erro_regra(e):
    return jsonify({"erro": e.mensagem}), e.status


@bp.errorhandler(ErroIntegracao)
def _erro_integracao(e):
    return jsonify({"erro": e.mensagem}), e.status


def _json():
    return request.get_json(silent=True) or {}


@bp.get("/api/pets")
def listar():
    return jsonify(regras.listar())


@bp.get("/api/pets/<int:pet_id>")
def obter(pet_id):
    # com ?simples=1 não consulta o tutor (útil para o serviço de consultas)
    if request.args.get("simples") == "1":
        return jsonify(regras.obter(pet_id).to_dict())
    return jsonify(regras.obter_com_tutor(pet_id))


@bp.post("/api/pets")
def criar():
    return jsonify(regras.criar(_json()).to_dict()), 201


@bp.put("/api/pets/<int:pet_id>")
def atualizar(pet_id):
    return jsonify(regras.atualizar(pet_id, _json()).to_dict())


@bp.delete("/api/pets/<int:pet_id>")
def remover(pet_id):
    regras.remover(pet_id)
    return "", 204
