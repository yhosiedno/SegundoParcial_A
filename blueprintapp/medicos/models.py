from blueprintapp import db

class Medico(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    especialidad = db.Column(db.String(120), nullable=False)

    citas = db.relationship("Cita", backref="medico", lazy=True)