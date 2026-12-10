
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User
# from empresas.models import Empresas , Sucursales

class Modulos(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)
    estado = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Modulo'
        verbose_name_plural = 'Modulos'

    def __str__(self):
        return self.nombre

class Roles_usuario(models.Model):
    rol_nombre = models.CharField(max_length=150)
    rol_codigo = models.CharField(max_length=20, unique=True)
    rol_descripcion = models.TextField(max_length=230, null=True, blank=True)

    estado = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Rol de usuario'
        verbose_name_plural = 'Roles de usuario'

    def __str__(self):
        return self.rol_nombre

class Puestos_laborales(models.Model):

    cargo_laboral = models.CharField(max_length=120)

    cargo_codigo = models.CharField(max_length=20, unique=True , null=True )


    cargo_descripcion = models.TextField(
        max_length=200,
        blank=True,
        null=True
    )

    estado = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Puesto laboral'
        verbose_name_plural = 'Puestos laborales'

    def __str__(self):
        return self.cargo_laboral

class Modulos_permisos(models.Model):

    empleado = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    permisos = models.JSONField(default=dict, blank=True)

    class Meta:
        verbose_name = 'Modulo_permios'
        verbose_name_plural = 'Modulos_permisos'

    def __str__(self):
        return f'Permisos de {self.empleado}'







