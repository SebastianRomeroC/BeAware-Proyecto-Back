from core.models import Personalidad, UsuarioPersonalidad, EstadisticaDiaria

class CoreRepository:
    def get_all_personalities(self):
        return Personalidad.objects.all()

    def asignar_personalidad(self, user, personalidad_id):

        personalidad_obj = Personalidad.objects.get(pk=personalidad_id)
        
        obj, created = UsuarioPersonalidad.objects.update_or_create(
            user=user,
            defaults={'personalidad': personalidad_obj}
        )
        return obj

    def guardar_estadistica(self, user, horas):

        return EstadisticaDiaria.objects.create(user=user, horas_uso=horas)

    def get_stats_by_user(self, user):

        return EstadisticaDiaria.objects.filter(user=user).order_by('fecha')