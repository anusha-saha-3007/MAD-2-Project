from flask import Flask

from config import config
from extensions import api, db, jwt, migrate
from routes import register_routes
from scripts.create_superuser import create_superuser
from sys import argv


def create_app():
    app = Flask(__name__)
    app = config(app)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    api.init_app(app)
    jwt.init_app(app)

    with app.app_context():
        # Create the database tables
        db.create_all()
        if argv and len(argv) > 1 and argv[1] in ["create-superuser", "run"]:
            create_superuser()

    # Register routes
    register_routes()
    return app


app = create_app()
