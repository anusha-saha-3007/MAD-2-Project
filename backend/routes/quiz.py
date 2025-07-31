import marshmallow as ma

from models import Chapter, Quiz

from .crud import scaffold_admin_crud


class QuizSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    name = ma.fields.String(required=True)
    description = ma.fields.String(required=True)
    date = ma.fields.Date(required=True)
    duration = ma.fields.Int(required=True)

    chapter_id = ma.fields.Int(required=True)

    questions = ma.fields.Nested("QuestionSchema", many=True, dump_only=True)

    @ma.validates("chapter_id")
    def validate_chapter_id(self, value, **kwargs):
        if not Chapter.query.get(value):
            raise ma.ValidationError(
                f"Chapter with id={value} does not exist."
            )


class QuizQuerySchema(ma.Schema):
    name = ma.fields.String()
    description = ma.fields.String()
    date = ma.fields.Date()
    chapter_id = ma.fields.Int()


blp_quiz = scaffold_admin_crud(
    name="quizzes",
    model=Quiz,
    schema=QuizSchema,
    query_schema=QuizQuerySchema,
    url_prefix="/quizzes",
    description="Operations on Quizzes",
)
