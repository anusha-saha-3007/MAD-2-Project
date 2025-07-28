import marshmallow as ma

from models import Option, Question

from .crud import scaffold_admin_crud


class OptionSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    text = ma.fields.String(required=True)
    is_correct = ma.fields.Boolean(required=False)

    question_id = ma.fields.Int(required=True)

    @ma.validates("question_id")
    def validate_question_id(self, value, **kwargs):
        if not Question.query.get(value):
            raise ma.ValidationError(
                f"Question with id={value} does not exist."
            )


class OptionQuerySchema(ma.Schema):
    text = ma.fields.String()
    is_correct = ma.fields.Boolean()
    question_id = ma.fields.Int()


blp_option = scaffold_admin_crud(
    name="options",
    model=Option,
    schema=OptionSchema,
    query_schema=OptionQuerySchema,
    url_prefix="/options",
    description="Operations on Options",
)
