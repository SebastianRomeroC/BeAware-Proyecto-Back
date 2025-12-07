from users.models import User

class UserRepository:
    
    def get_all(self):
        return User.objects.all()

    def get_by_email(self, email):
        try:
            return User.objects.get(email=email)
        except User.DoesNotExist:
            return None

    def create_user(self, validated_data):
        return User.objects.create_user(**validated_data)