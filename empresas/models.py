from django.db import models
from django.contrib.auth.models import User


class Empresas(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.PROTECT,
        related_name='empresa'
    )

    nombre_empresa = models.CharField(max_length=150)
    ruc = models.CharField(max_length=13, unique=True)
    correo_empresa = models.EmailField(unique=True)
    telefono_empresa = models.CharField(max_length=15)
    ciudad = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    actividad = models.CharField(max_length=150)

    fecha_registro = models.DateTimeField(auto_now_add=True)
    estado = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Empresas'

    def __str__(self):
        return self.nombre_empresa


class Sucursales(models.Model):

    empresa = models.ForeignKey(
        Empresas,
        on_delete=models.PROTECT,
        related_name='sucursales'
    )

    nombre_sucursal = models.CharField(max_length=150)
    telefono = models.CharField(max_length=15)
    ciudad = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)

    fecha_registro = models.DateTimeField(auto_now_add=True)
    estado = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Sucursales'

    def __str__(self):
        return f'{self.nombre_sucursal} - {self.empresa.nombre_empresa}'


from usuarios.models import Roles_usuario , Puestos_laborales

class Empleados(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.PROTECT,
        related_name='empleado',
        null=True,
        blank=True
    )

    empresa = models.ForeignKey(
        Empresas,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    nombre_empleado = models.CharField(max_length=150)

    rol = models.ForeignKey(
        Roles_usuario,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='empleados'
    )

    puesto_laboral = models.ForeignKey(
        Puestos_laborales,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='empleados'
    )

    sucursal = models.ForeignKey(
        Sucursales,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    salario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00
    )

    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Empleado'
        verbose_name_plural = 'Empleados'

    def __str__(self):
        return f"{self.nombre_empleado} - {self.puesto_laboral or 'Sin puesto asignado'}"