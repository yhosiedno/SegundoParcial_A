from flask import Blueprint, render_template, request, redirect, url_for
from blueprintapp import db
from .models import Cita
from blueprintapp.medicos.models import Medico
from blueprintapp.pacientes.models import Paciente

bp_citas = Blueprint("bp_citas", __name__, template_folder="templates")

@bp_citas.route("/")
def index():
    citas = Cita.query.all()
    return render_template("cita/index.html", citas=citas)

@bp_citas.route("/create", methods=["GET", "POST"])
def create():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == "POST":
        fecha = request.form["fecha"]
        hora = request.form["hora"]
        medico_id = request.form["medico_id"]
        paciente_id = request.form["paciente_id"]

        nueva = Cita(
            fecha=fecha,
            hora=hora,
            medico_id=medico_id,
            paciente_id=paciente_id
        )

        db.session.add(nueva)
        db.session.commit()
        return redirect(url_for("bp_citas.index"))

    return render_template("cita/create.html", medicos=medicos, pacientes=pacientes)

@bp_citas.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    cita = Cita.query.get_or_404(id)
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()

    if request.method == "POST":
        cita.fecha = request.form["fecha"]
        cita.hora = request.form["hora"]
        cita.medico_id = request.form["medico_id"]
        cita.paciente_id = request.form["paciente_id"]

        db.session.commit()
        return redirect(url_for("bp_citas.index"))

    return render_template("cita/edit.html", cita=cita, medicos=medicos, pacientes=pacientes)

@bp_citas.route("/delete/<int:id>")
def delete(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    return redirect(url_for("bp_citas.index"))