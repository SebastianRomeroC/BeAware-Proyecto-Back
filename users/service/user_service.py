from users.repository.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    def register_user(self, validated_data):
        user = self.user_repository.create_user(validated_data)
        return user

    def list_users(self):
        return self.user_repository.get_all()