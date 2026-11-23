from flask import Blueprint, jsonify, request
import regras
from regras import ErroRegra

bp = Blueprint("tutores", __name__)


@bp.errorhandler(ErroRegra)
def _erro_regra(e):
    return jsonify({"erro": e.mensagem}), e.status


def _json():
    return request.get_json(silent=True) or {}


@bp.get("/api/tutores")
def listar():
    return jsonify(regras.listar())


@bp.get("/api/tutores/<int:tutor_id>")
def obter(tutor_id):
    return jsonify(regras.obter(tutor_id).to_dict())


@bp.post("/api/tutores")
def criar():
    return jsonify(regras.criar(_json()).to_dict()), 201


@bp.put("/api/tutores/<int:tutor_id>")
def atualizar(tutor_id):
    return jsonify(regras.atualizar(tutor_id, _json()).to_dict())


@bp.delete("/api/tutores/<int:tutor_id>")
def remover(tutor_id):
    regras.remover(tutor_id)
    return "", 204


# Alteração disparada pelo serviço de consultas
@bp.patch("/api/tutores/<int:tutor_id>/divida")
def ajustar_divida(tutor_id):
    return jsonify(regras.ajustar_divida(tutor_id, _json()).to_dict())
