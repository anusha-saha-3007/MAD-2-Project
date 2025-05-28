from flask import Flask
from config import config
from models import db
from api import api


app = None


def create_app():
    app = Flask(__name__)
    app = config(app)
    db.init_app(app)
    app.app_context().push()
    db.create_all()
    api.init_app(app)
    return app


app = create_app()
