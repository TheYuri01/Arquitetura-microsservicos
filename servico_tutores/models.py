from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Tutor(db.Model):
    __tablename__ = "tutores"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(30))
    email = db.Column(db.String(120))
    divida = db.Column(db.Float, nullable=False, default=0.0)
    ativo = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "telefone": self.telefone,
            "email": self.email,
            "divida": round(self.divida, 2),
            "ativo": self.ativo,
        }
