from src.core.models.User import User
def list_users():
    return User.query.all()