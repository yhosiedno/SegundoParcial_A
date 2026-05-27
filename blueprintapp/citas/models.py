from blueprintapp import db

class Cita(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String(20), nullable=False)
    hora = db.Column(db.String(20), nullable=False)

    medico_id = db.Column(db.Integer, db.ForeignKey("medico.id"), nullable=False)
    paciente_id = db.Column(db.Integer, db.ForeignKey("paciente.id"), nullable=False)