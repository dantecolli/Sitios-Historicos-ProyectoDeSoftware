from src.core.models.User import User
def list_users():
    users = User.query.all()
    return [
            {"id": user.id, "name": user.name, "email": user.email, "role": user.role}
            for user in users
        ]