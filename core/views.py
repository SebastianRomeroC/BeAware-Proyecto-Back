from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from core.service.core_service import CoreService
from core.serializers.core_serializers import (
    PersonalidadSerializer, 
    EstadisticaDiariaSerializer
)

class PersonalidadView(APIView):
    def get(self, request):
        service = CoreService()
        personalidades = service.obtener_personalidades()
        serializer = PersonalidadSerializer(personalidades, many=True)
        return Response(serializer.data)

class ElegirPersonalidadView(APIView):
    permission_classes = [IsAuthenticated] 

    def post(self, request):
        service = CoreService()
        try:
            service.elegir_personalidad(request.user, request.data)
            return Response({"message": "Personalidad guardada con éxito"})
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class EstadisticaView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        service = CoreService()
        stats = service.ver_mi_progreso(request.user)
        serializer = EstadisticaDiariaSerializer(stats, many=True)
        return Response(serializer.data)

    def post(self, request):
        service = CoreService()
        try:
            service.registrar_tiempo(request.user, request.data)
            return Response({"message": "Tiempo registrado"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)