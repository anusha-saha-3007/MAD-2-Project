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
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_HOST": "localhost",
    "CACHE_REDIS_PORT": 6379,
    "CACHE_REDIS_DB": 1,
    "CELERY_BROKER_URL": "redis://localhost:6379/4",
    "CELERY_RESULT_BACKEND": "redis://localhost:6379/5",
    "REDIS_URL": "redis://localhost:6379/6",
    "SMTP_SERVER_HOST": "localhost",
    "SMTP_SERVER_PORT": 1025,
    "SMTP_SERVER_EMAIL": "admin@localhost",
    "SMTP_SERVER_PASSWORD": "pasword",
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
