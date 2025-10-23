from django.db import models
from django.contrib.auth.models import User

# Create your models here.

from django.conf import settings


class Inmueble(models.Model):
    TIPOS = [
        ('TERRENO', 'Terreno'),
        ('CASA', 'Casa'),
        ('EDIFICIO', 'Edificio'),
        ('APARTAMENTO', 'Apartamento'),
        ('LOCAL', 'Local'),
        ('OTRA', 'Otra'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    tipo_otro = models.CharField(max_length=100, blank=True, null=True, help_text='Si eliges "Otra", especifica aquí')
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    valor_arriendo = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)
    imagen = models.ImageField(upload_to='inmuebles/', blank=True, null=True)

    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='inmuebles',
        null=True,
        blank=True
    )

    def tipo_mostrar(self):
        return self.tipo_otro if self.tipo == 'OTRA' and self.tipo_otro else dict(self.TIPOS).get(self.tipo, self.tipo)

    def __str__(self):
        return self.nombre
