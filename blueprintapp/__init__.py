# blueprintapp/__init__.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)

    # Configuración de SQLite
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///medicontroller.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "secretkey123"

    # Inicializar DB
    db.init_app(app)
    migrate.init_app(app, db)

    # Importar modelos (necesario para migraciones)
    from blueprintapp.medicos.models import Medico
    from blueprintapp.pacientes.models import Paciente
    from blueprintapp.citas.models import Cita

    # Registrar blueprints
    from blueprintapp.medicos.routes import bp_medicos
    from blueprintapp.pacientes.routes import bp_pacientes
    from blueprintapp.citas.routes import bp_citas
    from blueprintapp.core.routes import core_bp

    app.register_blueprint(core_bp) 
    app.register_blueprint(bp_medicos, url_prefix="/medicos")
    app.register_blueprint(bp_pacientes, url_prefix="/pacientes")
    app.register_blueprint(bp_citas, url_prefix="/citas")

    return app