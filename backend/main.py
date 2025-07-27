from flask import Flask
from extensions import db, migrate, api
from config import config
from routes import register_routes


def create_app():
    app = Flask(__name__)
    app = config(app)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    api.init_app(app)

    with app.app_context():
        # Create the database tables
        db.create_all()

    # Register routes
    register_routes()
    return app


app = create_app()
