from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Veterinario(db.Model):
    __tablename__ = "veterinarios"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    crmv = db.Column(db.String(30), nullable=False, unique=True)
    especialidade = db.Column(db.String(60))
    ativo = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "crmv": self.crmv,
            "especialidade": self.especialidade,
            "ativo": self.ativo,
        }
