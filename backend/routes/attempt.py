from datetime import date

import marshmallow as ma
from flask.views import MethodView
from flask_jwt_extended import get_jwt_identity
from flask_smorest import Blueprint, abort

from decorators import role_required
from extensions import db
from models import Attempt, Option, Quiz, Role, Submission
from utils import cmp_date

blp_attempt = Blueprint(
    "attempt",
    "attempt",
    url_prefix="/submission",
    description="Attempt Operations",
)


class SubmissionSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    attempt_id = ma.fields.Int(required=True, dump_only=True)
    option_id = ma.fields.Int(required=True)

    @ma.validates("option_id")
    def validate_option_id(self, value, **kwargs):
        if not Option.query.get(value):
            raise ma.ValidationError(f"Option with id={value} does not exist.")


class AttemptSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    user_id = ma.fields.String(required=True, dump_only=True)
    quiz_id = ma.fields.Int(required=True)
    timestamp = ma.fields.DateTime(dump_only=True)
    score = ma.fields.Method("get_score", dump_only=True)

    submissions = ma.fields.Nested("SubmissionSchema", many=True)

    @staticmethod
    def get_score(obj):
        return obj.score  # accesses the @property on the model

    @ma.validates("quiz_id")
    def validate_quiz_id(self, value, **kwargs):
        if not Quiz.query.get(value):
            raise ma.ValidationError(f"Quiz with id={value} does not exist.")


@blp_attempt.route("/")
class AttemptList(MethodView):
    @role_required(Role.USER)
    @blp_attempt.response(200, AttemptSchema(many=True))
    def get(self):
        """Get all submissions by current user"""
        user_id = get_jwt_identity()
        attempts = Attempt.query.filter_by(user_id=user_id).all()
        return attempts

    @role_required(Role.USER)
    @blp_attempt.arguments(AttemptSchema)
    @blp_attempt.response(201, AttemptSchema)
    def post(self, data):
        """Create a new quiz attempt"""
        user_id = get_jwt_identity()
        quiz = Quiz.query.get(data["quiz_id"])
        assert quiz, "Quiz not found"
        today = date.today()
        if cmp_date(quiz.date, today) is False:
            message = (
                "Quiz can only be attempted"
                f" on the scheduled date: {quiz.date}."
                f" Today is {today}"
            )
            abort(
                400,
                message=message,
            )
        new_attempt = Attempt(user_id=user_id, quiz_id=data["quiz_id"])
        db.session.add(new_attempt)
        submissions = data.get("submissions", [])
        for submission in submissions:
            option = Option.query.get(submission["option_id"])
            assert option, (
                f"Option with id={submission['option_id']} does not exist."
            )
            if option.question.quiz_id != new_attempt.quiz_id:
                abort(400, message="Option does not belong to the quiz")
            new_sub = Submission(**submission, attempt_id=new_attempt.id)
            db.session.add(new_sub)

        db.session.commit()
        return new_attempt, 201
