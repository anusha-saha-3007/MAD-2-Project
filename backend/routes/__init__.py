from extensions import api

from .subject import blp_subject
from .chapter import blp_chapter
from .quiz import blp_quiz
from .question import blp_question
from .option import blp_option


def register_routes():
    api.register_blueprint(blp_subject)
    api.register_blueprint(blp_chapter)
    api.register_blueprint(blp_quiz)
    api.register_blueprint(blp_question)
    api.register_blueprint(blp_option)
