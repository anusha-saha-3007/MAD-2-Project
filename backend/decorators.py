from functools import wraps

from flask_jwt_extended import verify_jwt_in_request
from flask_smorest import abort

from models import Role, User
from utils import get_user


def auth_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        user: User = get_user()
        if not user or not user.active:
            abort(401, message="Authentication required")
        return fn(*args, **kwargs)

    return wrapper


def role_required(required_role: Role):
    def decorator(fn):
        @wraps(fn)
        @auth_required
        def wrapper(*args, **kwargs):
            user: User = get_user()

            if user.role != required_role:
                abort(
                    403,
                    message=(
                        f"{required_role.value.capitalize()} role required"
                    ),
                )

            return fn(*args, **kwargs)

        return wrapper

    return decorator
