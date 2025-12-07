from rest_framework import serializers
from core.models import Personalidad, UsuarioPersonalidad, EstadisticaDiaria

class PersonalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personalidad
        fields = ['id', 'nombre', 'descripcion', 'codigo']

class SeleccionPersonalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioPersonalidad
        fields = ['personalidad'] 

class EstadisticaDiariaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadisticaDiaria
        fields = ['id', 'fecha', 'horas_uso', 'meta_cumplida']
        read_only_fields = ['fecha']