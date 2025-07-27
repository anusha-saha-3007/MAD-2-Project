import marshmallow as ma
from models import Question, Option, Submission, Attempt, Quiz
from flask_smorest import Blueprint

blp_submission = Blueprint(
    'submissions',
    'submissions',
    url_prefix='/submissions',
    description='Operations on Submissions'
)
