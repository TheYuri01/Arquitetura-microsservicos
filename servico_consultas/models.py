from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Consulta(db.Model):
    __tablename__ = "consultas"
    id = db.Column(db.Integer, primary_key=True)
    # Apenas ids dos outros serviços (sem ForeignKey entre bancos)
    pet_id = db.Column(db.Integer, nullable=False)
    tutor_id = db.Column(db.Integer, nullable=False)
    veterinario_id = db.Column(db.Integer, nullable=False)
    data = db.Column(db.String(10), nullable=False)  # AAAA-MM-DD
    motivo = db.Column(db.String(200))
    valor = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="agendada")
    criada_em = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "pet_id": self.pet_id,
            "tutor_id": self.tutor_id,
            "veterinario_id": self.veterinario_id,
            "data": self.data,
            "motivo": self.motivo,
            "valor": round(self.valor, 2),
            "status": self.status,
        }
