from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from users.serializers.user_serializer import UserRegistrationSerializer
from users.service.user_service import UserService

class RegisterView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_service = UserService()

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        
        if serializer.is_valid():

            self.user_service.register_user(serializer.validated_data)
            
            return Response(
                {"message": "Usuario creado exitosamente"}, 
                status=status.HTTP_201_CREATED
            )
        

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)