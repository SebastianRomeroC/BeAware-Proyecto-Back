from django.db import models
from django.conf import settings 

class Personalidad(models.Model):
    nombre = models.CharField(max_length=50)
    descripcion = models.TextField()
    codigo = models.CharField(max_length=20, unique=True) 
    def __str__(self):
        return self.nombre

class UsuarioPersonalidad(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    personalidad = models.ForeignKey(Personalidad, on_delete=models.CASCADE)
    fecha_seleccion = models.DateTimeField(auto_now=True)

class EstadisticaDiaria(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    horas_uso = models.DecimalField(max_digits=4, decimal_places=1)
    meta_cumplida = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'fecha')