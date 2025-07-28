import marshmallow as ma

from models import Subject

from .chapter import ChapterSchema
from .crud import scaffold_admin_crud


class SubjectSchema(ma.Schema):
    id = ma.fields.Int(dump_only=True)
    name = ma.fields.String(required=True)
    description = ma.fields.String(required=True)

    chapters = ma.fields.Nested(ChapterSchema, many=True, dump_only=True)


class SubjectQuerySchema(ma.Schema):
    name = ma.fields.String()
    description = ma.fields.String()


blp_subject = scaffold_admin_crud(
    name="subjects",
    model=Subject,
    schema=SubjectSchema,
    query_schema=SubjectQuerySchema,
    url_prefix="/subjects",
    description="Operations on Subjects",
)
