from extensions import db
from models import Role, User


def create_superuser():
    """Create a superuser with admin role."""
    if User.query.filter_by(role=Role.ADMIN).first():
        print("Superuser already exists.")
        return
    user = User(email="admin@example.com", password="admin", role=Role.ADMIN)
    db.session.add(user)
    db.session.commit()
    print("Superuser created.")
