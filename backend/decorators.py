
from functools import wraps
from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request
from flask_smorest import abort
from models import Role, User


def role_required(required_role: Role):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            user_id = get_jwt_identity()
            user = User.query.get(user_id)

            if not user:
                abort(401, message="User not found")

            if user.role != required_role:
                abort(
                    403,
                    message=f"{required_role.value.capitalize()} role required"
                )

            return fn(*args, **kwargs)
        return wrapper
    return decorator
