from flask.views import MethodView
from flask_smorest import Blueprint, abort

from decorators import auth_required, role_required
from extensions import cache, db
from models import Role


def scaffold_admin_crud(
    name: str,
    model,
    schema,
    query_schema=None,
    url_prefix=None,
    description=None,
):
    blp = Blueprint(
        name,
        name,
        url_prefix=url_prefix or f"/{name}",
        description=description or f"{name} operations",
    )

    @blp.route("/")
    class ListView(MethodView):
        @auth_required
        @cache.cached(timeout=10, query_string=True)
        @blp.response(200, schema(many=True))
        @(
            blp.arguments(query_schema, location="query")
            if query_schema
            else (lambda f: f)
        )
        def get(self, args=None):
            query = model.query
            if query_schema and args:
                for key, value in args.items():
                    if isinstance(value, str) and value:
                        query = query.filter(
                            getattr(model, key).ilike(f"%{value}%")
                        )
                    elif value is not None:
                        query = query.filter(getattr(model, key) == value)
            return query.all()

        @role_required(Role.ADMIN)
        @blp.arguments(schema)
        @blp.response(201, schema)
        def post(self, data):
            instance = model(**data)
            db.session.add(instance)
            db.session.commit()
            cache.clear()
            return instance

    @blp.route("/<int:item_id>")
    class DetailView(MethodView):
        @auth_required
        @blp.response(200, schema)
        def get(self, item_id):
            item = model.query.get(item_id)
            if not item:
                abort(404, message=f"{name.capitalize()} not found")
            return item

        @role_required(Role.ADMIN)
        @blp.arguments(schema)
        @blp.response(200, schema)
        def put(self, data, item_id):
            item = model.query.get(item_id)
            if not item:
                abort(404, message=f"{name.capitalize()} not found")
            for key, value in data.items():
                setattr(item, key, value)
            db.session.commit()
            cache.clear()
            return item

        @role_required(Role.ADMIN)
        @blp.response(204)
        def delete(self, item_id):
            item = model.query.get(item_id)
            if not item:
                abort(404, message=f"{name.capitalize()} not found")
            db.session.delete(item)
            db.session.commit()
            cache.clear()

    return blp
