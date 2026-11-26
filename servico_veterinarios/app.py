import os
import time
from flask import Flask, request, g
from models import db

NOME = "veterinarios"
PORTA = 5003


def criar_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///veterinarios.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.json.ensure_ascii = False
    db.init_app(app)

    from rotas import bp
    app.register_blueprint(bp)

    @app.get("/api/health")
    def health():
        return {"status": "no ar", "servico": NOME}

    @app.before_request
    def _inicio():
        g.t0 = time.time()
        print(f"<<< [{NOME}] recebido {request.method} {request.path}", flush=True)

    @app.after_request
    def _fim(resp):
        ms = (time.time() - g.get("t0", time.time())) * 1000
        print(f">>> [{NOME}] respondeu {resp.status_code} ({ms:.0f} ms)", flush=True)
        return resp

    with app.app_context():
        db.create_all()
        import regras
        regras.popular_exemplo()
    return app


app = criar_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", PORTA)), debug=False)
