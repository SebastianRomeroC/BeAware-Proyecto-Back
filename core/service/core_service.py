from core.repository.core_repository import CoreRepository

class CoreService:
    def __init__(self):
        self.repository = CoreRepository()

    def obtener_personalidades(self):
        return self.repository.get_all_personalities()

    def elegir_personalidad(self, user, data):
        personalidad_id = data.get('personalidad')
        return self.repository.asignar_personalidad(user, personalidad_id)

    def registrar_tiempo(self, user, data):
        horas = data.get('horas_uso')
        return self.repository.guardar_estadistica(user, horas)

    def ver_mi_progreso(self, user):
        return self.repository.get_stats_by_user(user)