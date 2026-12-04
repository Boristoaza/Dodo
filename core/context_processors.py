from usuarios.models import Modulos_permisos

def modulos_activos(request):

    if not request.user.is_authenticated:
        return {}

    modulo_permiso = Modulos_permisos.objects.filter(
        empleado=request.user
    ).first()

    if not modulo_permiso:
        return {'modulos_activos': []}

    permisos = modulo_permiso.permisos

    modulos = [
        modulo
        for modulo, permiso in permisos.items()
        if permiso.get('activo', False)
    ]

    return {'modulos_activos': modulos}