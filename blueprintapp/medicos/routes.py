from flask import Blueprint, render_template, request, redirect, url_for
from blueprintapp import db
from .models import Medico

bp_medicos = Blueprint("bp_medicos", __name__, template_folder="templates")

@bp_medicos.route("/")
def index():
    medicos = Medico.query.all()
    return render_template("medico/index.html", medicos=medicos)

@bp_medicos.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nombre = request.form["nombre"]
        especialidad = request.form["especialidad"]

        nuevo = Medico(nombre=nombre, especialidad=especialidad)
        db.session.add(nuevo)
        db.session.commit()

        return redirect(url_for("bp_medicos.index"))

    return render_template("medico/create.html")

@bp_medicos.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    medico = Medico.query.get_or_404(id)

    if request.method == "POST":
        medico.nombre = request.form["nombre"]
        medico.especialidad = request.form["especialidad"]

        db.session.commit()
        return redirect(url_for("bp_medicos.index"))

    return render_template("medico/edit.html", medico=medico)

@bp_medicos.route("/delete/<int:id>")
def delete(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    return redirect(url_for("bp_medicos.index"))