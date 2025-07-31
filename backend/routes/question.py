import marshmallow as ma

from models import Question, Quiz

from .crud import scaffold_admin_crud


class QuestionSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    text = ma.fields.String(required=True)
    is_msq = ma.fields.Boolean(required=False)

    quiz_id = ma.fields.Int(required=True)
    options = ma.fields.Nested("OptionSchema", many=True, dump_only=True)

    @ma.validates("quiz_id")
    def validate_quiz_id(self, value, **kwargs):
        if not Quiz.query.get(value):
            raise ma.ValidationError(f"Quiz with id={value} does not exist.")


class QuestionQuerySchema(ma.Schema):
    text = ma.fields.String()
    is_msq = ma.fields.Boolean()
    quiz_id = ma.fields.Int()


blp_question = scaffold_admin_crud(
    name="questions",
    model=Question,
    schema=QuestionSchema,
    query_schema=QuestionQuerySchema,
    url_prefix="/questions",
    description="Operations on Questions",
)
