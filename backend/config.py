from datetime import timedelta
from os import getenv

from dotenv import load_dotenv

ENVS = {
    "FLASK_DEBUG": None,
    "FLASK_APP": None,
    "SQLALCHEMY_DATABASE_URI": None,
    "SQLALCHEMY_TRACK_MODIFICATIONS": None,
    "SECRET_KEY": None,
    "ADMIN_EMAIL": None,
    "ADMIN_PASSWORD": None,
    "API_TITLE": "Quiz API",
    "API_VERSION": "1.0.0",
    "OPENAPI_VERSION": "3.0.2",
    "OPENAPI_URL_PREFIX": "/api",
    "OPENAPI_SWAGGER_UI_PATH": "/swagger-ui",
    "OPENAPI_SWAGGER_UI_URL": "https://cdn.jsdelivr.net/npm/swagger-ui-dist/",
    "JWT_SECRET_KEY": None,
    "JWT_ACCESS_TOKEN_EXPIRES": timedelta(hours=1),
}


def config(app):
    load_dotenv()
    for env in ENVS:
        value = ENVS[env] or getenv(env)
        if value is not None:
            app.config[env] = value
        else:
            raise ValueError(f"Environment variable {env} is not set.")

    return app
