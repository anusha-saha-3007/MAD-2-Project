from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import create_access_token, get_jwt_identity
from models import Role, User
from extensions import db
import marshmallow as ma
from decorators import role_required

blp_auth = Blueprint("auth", "auth", url_prefix="/auth",
                     description="Authentication")


class UserSchema(ma.Schema):
    id = ma.fields.String(dump_only=True)
    email = ma.fields.Email(required=True)
    password = ma.fields.String(required=True, load_only=True)
    role = ma.fields.Enum(Role, required=True, dump_only=True)


class TokenSchema(ma.Schema):
    access_token = ma.fields.String(dump_only=True)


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
        if not user or not user.verify_password(user_data["password"]):
            abort(401, message="Invalid credentials")
        token = create_access_token(identity=user.id)
        return {"access_token": token}


@blp_auth.route("/me")
class Profile(MethodView):
    @role_required(Role.USER)
    @blp_auth.response(200, UserSchema)
    def get(self):
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user:
            abort(404, message="User not found")
        return user


@blp_auth.route('/users')
class UserList(MethodView):
    @role_required(Role.ADMIN)
    @blp_auth.response(200, UserSchema(many=True))
    def get(self):
        users = User.query.all()
        return users
