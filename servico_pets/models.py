from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Pet(db.Model):
    __tablename__ = "pets"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    especie = db.Column(db.String(40), nullable=False)
    raca = db.Column(db.String(60))
    # Apenas o id do tutor (sem ForeignKey: o tutor vive em outro banco/serviço)
    tutor_id = db.Column(db.Integer, nullable=False)
    ativo = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "especie": self.especie,
            "raca": self.raca,
            "tutor_id": self.tutor_id,
            "ativo": self.ativo,
        }
