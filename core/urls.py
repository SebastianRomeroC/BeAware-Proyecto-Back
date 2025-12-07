from django.urls import path
from core.views import PersonalidadView, ElegirPersonalidadView, EstadisticaView

urlpatterns = [
    path('personalidades/', PersonalidadView.as_view(), name='listar_personalidades'),
    
    path('personalidades/elegir/', ElegirPersonalidadView.as_view(), name='elegir_personalidad'),
    
    path('estadisticas/', EstadisticaView.as_view(), name='estadisticas'),
]