from sys import argv

from celery import Task
from flask import Flask
from flask_cors import CORS

from config import config
from extensions import api, cache, celery, db, jwt, migrate
from jobs import register_manual_jobs
from routes import register_routes
from scripts.create_superuser import create_superuser


def create_app():
    app = Flask(__name__)
    app = config(app)
    CORS(app)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    api.init_app(app)
    jwt.init_app(app)
    cache.init_app(app)

    with app.app_context():
        # Create the database tables
        db.create_all()
        if argv and len(argv) > 1 and argv[1] in ["create-superuser", "run"]:
            create_superuser()

    # Register routes
    register_routes()
    register_manual_jobs()
    return app


app = create_app()


class ContextTask(Task):
    def __call__(self, *args, **kwargs):
        with app.app_context():
            return super(ContextTask, self).__call__(*args, **kwargs)


celery.conf.update(
    broker_url=app.config["CELERY_BROKER_URL"],
    result_backend=app.config["CELERY_RESULT_BACKEND"],
    timezone="Asia/Kolkata",
    enable_utc=True,
)
celery.Task = ContextTask
celery.autodiscover_tasks(["jobs"], force=True)
