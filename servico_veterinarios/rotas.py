from flask import Blueprint, jsonify, request
import regras
from regras import ErroRegra

bp = Blueprint("veterinarios", __name__)


@bp.errorhandler(ErroRegra)
def _erro_regra(e):
    return jsonify({"erro": e.mensagem}), e.status


def _json():
    return request.get_json(silent=True) or {}


@bp.get("/api/veterinarios")
def listar():
    return jsonify(regras.listar())


@bp.get("/api/veterinarios/<int:vet_id>")
def obter(vet_id):
    return jsonify(regras.obter(vet_id).to_dict())


@bp.post("/api/veterinarios")
def criar():
    return jsonify(regras.criar(_json()).to_dict()), 201


@bp.put("/api/veterinarios/<int:vet_id>")
def atualizar(vet_id):
    return jsonify(regras.atualizar(vet_id, _json()).to_dict())


@bp.delete("/api/veterinarios/<int:vet_id>")
def remover(vet_id):
    regras.remover(vet_id)
    return "", 204
