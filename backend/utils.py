from datetime import date, datetime

from flask_jwt_extended import get_jwt_identity

from models import User


def get_user():
    user_id = get_jwt_identity()
    return User.query.get(user_id)


def cmp_date(date1: str | date, date2: str | date) -> bool:
    if isinstance(date1, str):
        date1 = datetime.strptime(date1, "%Y-%m-%d").date()
    if isinstance(date2, str):
        date2 = datetime.strptime(date2, "%Y-%m-%d").date()
    return date1 == date2
