import marshmallow as ma
from flask.views import MethodView
from flask_jwt_extended import create_access_token
from flask_smorest import Blueprint, abort

from decorators import auth_required, role_required
from extensions import db
from models import Role, User
from utils import get_user

blp_auth = Blueprint(
    "auth", "auth", url_prefix="/auth", description="Authentication"
)


class UserSchema(ma.Schema):
    id = ma.fields.String(dump_only=True)
    name = ma.fields.String(required=False)
    email = ma.fields.Email(required=True)
    password = ma.fields.String(required=True, load_only=True)
    role = ma.fields.Enum(Role, dump_only=True)
    active = ma.fields.Boolean(dump_only=True)


class TokenSchema(ma.Schema):
    access_token = ma.fields.String(dump_only=True)
    user = ma.fields.Nested(UserSchema, dump_only=True)


class UserQuerySchema(ma.Schema):
    email = ma.fields.String()
    name = ma.fields.String()
    role = ma.fields.Enum(Role)
    active = ma.fields.Boolean()


@blp_auth.route("/register")
class Register(MethodView):
    @blp_auth.arguments(UserSchema)
    @blp_auth.response(201, UserSchema)
    def post(self, user_data):
        if User.query.filter_by(email=user_data["email"]).first():
            abort(400, message="Email already registered")
        user = User(email=user_data["email"], password=user_data["password"])
        db.session.add(user)
        db.session.commit()
        return user


@blp_auth.route("/login")
class Login(MethodView):
    @blp_auth.response(200, TokenSchema)
    @blp_auth.arguments(UserSchema)
    def post(self, user_data):
        user = User.query.filter_by(email=user_data["email"]).first()
        if (
            not user
            or not user.active
            or not user.verify_password(user_data["password"])
        ):
            abort(401, message="Invalid credentials")
        token = create_access_token(identity=user.id)
        payload = {"access_token": token, "user": user}
        return payload


@blp_auth.route("/me")
class Profile(MethodView):
    @auth_required
    @blp_auth.response(200, UserSchema)
    def get(self):
        return get_user()

    @auth_required
    @blp_auth.arguments(UserSchema)
    @blp_auth.response(200, UserSchema)
    def put(self, user_data):
        user = get_user()
        existing_user = User.query.filter_by(email=user_data["email"]).first()
        if existing_user and existing_user.id != user.id:
            abort(400, message="Email already registered")

        for key, value in user_data.items():
            setattr(user, key, value)

        db.session.commit()
        return user

    @auth_required
    @blp_auth.response(204)
    def delete(self):
        user = get_user()
        user.active = False
        db.session.commit()


@blp_auth.route("/users")
class UserList(MethodView):
    @role_required(Role.ADMIN)
    @blp_auth.arguments(UserQuerySchema, location="query")
    @blp_auth.response(200, UserSchema(many=True))
    def get(self, user_data):
        query = User.query
        for key, value in user_data.items():
            if isinstance(value, str) and value:
                query = query.filter(getattr(User, key).ilike(f"%{value}%"))
            elif value is not None:
                query = query.filter(getattr(User, key) == value)
        return query.all()
