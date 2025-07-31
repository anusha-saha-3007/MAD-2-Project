import marshmallow as ma

from models import Chapter, Subject

from .crud import scaffold_admin_crud


class ChapterSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    name = ma.fields.String(required=True)
    description = ma.fields.String(required=True)
    subject_id = ma.fields.Int(required=True)

    quizzes = ma.fields.Nested("QuizSchema", many=True, dump_only=True)

    @ma.validates("subject_id")
    def validate_subject_id(self, value, **kwargs):
        if not Subject.query.get(value):
            raise ma.ValidationError(
                f"Subject with id={value} does not exist."
            )


class ChapterQuerySchema(ma.Schema):
    name = ma.fields.String()
    description = ma.fields.String()
    subject_id = ma.fields.Int()


blp_chapter = scaffold_admin_crud(
    name="chapters",
    model=Chapter,
    schema=ChapterSchema,
    query_schema=ChapterQuerySchema,
    url_prefix="/chapters",
    description="Operations on Chapters",
)
