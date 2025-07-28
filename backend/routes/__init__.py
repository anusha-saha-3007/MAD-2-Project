from extensions import api

from .auth import blp_auth
from .chapter import blp_chapter
from .option import blp_option
from .question import blp_question
from .quiz import blp_quiz
from .subject import blp_subject
from .attempt import blp_attempt


def register_routes():
    api.register_blueprint(blp_subject)
    api.register_blueprint(blp_chapter)
    api.register_blueprint(blp_quiz)
    api.register_blueprint(blp_question)
    api.register_blueprint(blp_option)
    api.register_blueprint(blp_auth)
    api.register_blueprint(blp_attempt)
