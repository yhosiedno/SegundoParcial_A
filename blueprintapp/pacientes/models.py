from blueprintapp import db

class Paciente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)

    citas = db.relationship("Cita", backref="paciente", lazy=True)