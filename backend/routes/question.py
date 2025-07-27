import marshmallow as ma
from .crud import generate_crud_routes
from models import Question, Quiz


class QuestionSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    text = ma.fields.String(required=True)
    is_msq = ma.fields.Boolean(required=False)

    quiz_id = ma.fields.Int(required=True)

    @ma.validates('quiz_id')
    def validate_quiz_id(self, value, **kwargs):
        if not Quiz.query.get(value):
            raise ma.ValidationError(
                f"Quiz with id={value} does not exist.")


class QuestionQuerySchema(ma.Schema):
    text = ma.fields.String()
    is_msq = ma.fields.Boolean()


blp_question = generate_crud_routes(
    name='questions',
    model=Question,
    schema=QuestionSchema,
    query_schema=QuestionQuerySchema,
    url_prefix='/questions',
    description='Operations on Questions'
)
