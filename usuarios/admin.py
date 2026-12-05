from django.contrib import admin
from usuarios.models import Modulos , Modulos_permisos ,Roles_usuario , Puestos_laborales

admin.site.register(Modulos)
admin.site.register(Modulos_permisos)
admin.site.register(Roles_usuario)
admin.site.register(Puestos_laborales)
