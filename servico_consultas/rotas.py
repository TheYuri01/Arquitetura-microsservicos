from flask import Blueprint, jsonify, request
import regras
from regras import ErroRegra
from integracao import ErroIntegracao

bp = Blueprint("consultas", __name__)


@bp.errorhandler(ErroRegra)
def _erro_regra(e):
    return jsonify({"erro": e.mensagem}), e.status


@bp.errorhandler(ErroIntegracao)
def _erro_integracao(e):
    return jsonify({"erro": e.mensagem}), e.status


def _json():
    return request.get_json(silent=True) or {}


@bp.get("/api/consultas")
def listar():
    return jsonify(regras.listar())


@bp.get("/api/consultas/<int:consulta_id>")
def obter(consulta_id):
    return jsonify(regras.obter(consulta_id).to_dict())


@bp.post("/api/consultas")
def criar():
    return jsonify(regras.criar(_json()).to_dict()), 201


@bp.patch("/api/consultas/<int:consulta_id>/cancelar")
def cancelar(consulta_id):
    return jsonify(regras.cancelar(consulta_id).to_dict())
