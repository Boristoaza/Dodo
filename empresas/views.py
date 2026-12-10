
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Empresas, Sucursales, Empleados
from usuarios.models import   Modulos  , Modulos_permisos ,Roles_usuario , Puestos_laborales
from django.shortcuts import render, get_object_or_404


@login_required
def empresa_view(request):
    empresa = Empresas.objects.filter(usuario_id=request.user).get()
    sucursales = Sucursales.objects.filter(empresa=empresa).count()
    permisos = Modulos_permisos.objects.values()
    contexto =  {'sucursal':sucursales}

    return render(request, 'views/empresa.html' , contexto)


@login_required
def sucursal_view(request):

    empresa = Empresas.objects.get(usuario=request.user)
    sucursales = Sucursales.objects.filter(empresa=empresa).count()
    contexto =  {'sucursal':sucursales ,'empresa':empresa}


    if request.method == 'POST':

        nombre_sucursal = request.POST.get('nombre_sucursal')
        telefono = request.POST.get('telefono')
        ciudad = request.POST.get('ciudad')
        direccion = request.POST.get('direccion')

        Sucursales.objects.create(
            empresa=empresa,
            nombre_sucursal=nombre_sucursal,
            telefono=telefono,
            ciudad=ciudad,
            direccion=direccion
        )

        print('Sucursal guardada correctamente')

    return render(request, 'views/sucursal.html',contexto)

@login_required
def crear_sucursal_view(request):

    if request.method == 'POST':

        nombre_sucursal = request.POST.get('nombre_sucursal')
        telefono = request.POST.get('telefono')
        ciudad = request.POST.get('ciudad')
        direccion = request.POST.get('direccion')

        empresa = request.user.empresa

        Sucursales.objects.create(
            empresa=empresa,
            nombre_sucursal=nombre_sucursal,
            telefono=telefono,
            ciudad=ciudad,
            direccion=direccion,
        )

        messages.success(request, 'Sucursal registrada correctamente.')

        return redirect('empresas:sucursal')

    return render(request, 'forms/crear_sucursal.html')


@login_required
def listar_empleados(request):

    empresa = Empresas.objects.filter(usuario_id=request.user).get()
    empleado = Empleados.objects.filter(empresa=empresa)
    

    contexto = {'empleados':empleado}
    return render(request, 'views/listar_empleados.html',contexto)


@login_required
def registrar_empleados(request):

    empresa = Empresas.objects.filter(usuario_id=request.user).get()
    sucursal = Sucursales.objects.filter(empresa=empresa)

    roles_usuario =  Roles_usuario.objects.all().exclude(rol_nombre__in=['SUPERUSUARIO','ADMIN_EMPRESA'])
    puestos_laborales = Puestos_laborales.objects.all()
    

    contexto = {'empresas': empresa ,'roles':roles_usuario , 'puestos':puestos_laborales , 'sucursales':sucursal}

    if request.method == 'POST':

        nombre_empleado = request.POST.get('nombre_empleado')
        correo = request.POST.get('correo')
        password = request.POST.get('password')
        sucursal = request.POST.get('sucursal')
        salario = request.POST.get('salario')
        username = request.POST.get('username')
        empresa = Empresas.objects.filter(usuario_id=request.user).get()
        rol = request.POST.get('rol')
        puesto_laboral = request.POST.get('cargo')

        print("========== DATOS RECIBIDOS ==========")
        print(f"Nombre: {nombre_empleado}")
        print(f"Correo: {correo}")
        print(f"Password: {password}")
        print(f"Sucursal: {sucursal}")
        print(f"Salario: {salario}")
        print(f"Username: {username}")
        print(f"empresa: {empresa}")
        print(f"rol: {rol}")
        print(f"puesto laboral: {puesto_laboral}")




        print("=====================================")

        if User.objects.filter(username=username).exists():

            messages.error(request, 'El usuario ya existe.')

        else:

            usuario = User.objects.create_user(
                username=username,
                email=correo,
                password=password
            )

            Empleados.objects.create(
                usuario=usuario,
                empresa=empresa,
                nombre_empleado=nombre_empleado,
                sucursal_id=sucursal,
                salario=salario,
                puesto_laboral_id=puesto_laboral, 
                rol_id=rol,
            )

            messages.success(request, 'Empleado registrado correctamente.')

            return redirect('empresas:listar_empleados')

    return render(request, 'forms/registrar_empleados.html', contexto)


# def asig_modulos_permisos(request):

#     # Busca la empresa por el usuario
#     empresa = Empresas.objects.get(usuario=request.user)

#     # Solo trabajadores que NO tienen permisos asignados
#     trabajadores_sin_permisos = Empleados.objects.filter(
#         empresa=empresa
#     ).exclude(
#         usuario__in=Modulos_permisos.objects.values('empleado')
#     ).select_related('usuario').values(
#         'id',
#         'nombre_empleado',
#         'usuario_id'
#     )

    

#     modulos = Modulos.objects.filter(estado=True)

#     if request.method == 'POST':

#         empleado = request.POST.get('empleado')
#         print(f'este ese del permiso  {empleado}')

#         usuario = User.objects.get(id=int(empleado))

#         permisos = {}

#         for modulo in modulos:

#             modulo_activo = request.POST.get(f'modulo_{modulo.id}')

#             permisos[modulo.nombre] = {
#                 'activo': bool(modulo_activo),
#                 'consultar': request.POST.get(f'consultar_{modulo.id}') == 'on',
#                 'crear': request.POST.get(f'crear_{modulo.id}') == 'on',
#                 'editar': request.POST.get(f'editar_{modulo.id}') == 'on',
#                 'eliminar': request.POST.get(f'eliminar_{modulo.id}') == 'on',
#                 'aprobar': request.POST.get(f'aprobar_{modulo.id}') == 'on',
#                 'anular': request.POST.get(f'anular_{modulo.id}') == 'on',
#                 'exportar': request.POST.get(f'exportar_{modulo.id}') == 'on'
#             }

#         print(permisos)

#         # Modulos_permisos.objects.update_or_create(
#         #     empleado=usuario,
#         #     defaults={'permisos': permisos}
#         # )

#     contexto = {
#         'modulos': modulos,
#         'trabajadores_sin_permisos': trabajadores_sin_permisos
#     }

#     return render(request, 'views/modulos_permisos.html', contexto)



def asig_modulos_permisos(request):

    empresa = Empresas.objects.get(usuario=request.user)

    trabajadores_sin_permisos = Empleados.objects.filter(
        empresa=empresa
    ).exclude(
        usuario__in=Modulos_permisos.objects.values('empleado')
    ).select_related('usuario').values(
        'id',
        'nombre_empleado',
        'usuario_id'
    )

    modulos = Modulos.objects.filter(estado=True)

    if request.method == 'POST':

        empleado = request.POST.get('empleado')
        usuario = User.objects.get(id=int(empleado))

        permisos = {}

        for modulo in modulos:

            permisos[modulo.nombre] = {
                'activo': bool(request.POST.get(f'modulo_{modulo.id}')),
                'permisos': {
                    'consultar': request.POST.get(f'consultar_{modulo.id}') == 'on',
                    'crear': request.POST.get(f'crear_{modulo.id}') == 'on',
                    'editar': request.POST.get(f'editar_{modulo.id}') == 'on',
                    'eliminar': request.POST.get(f'eliminar_{modulo.id}') == 'on',
                    'aprobar': request.POST.get(f'aprobar_{modulo.id}') == 'on',
                    'anular': request.POST.get(f'anular_{modulo.id}') == 'on',
                    'exportar': request.POST.get(f'exportar_{modulo.id}') == 'on'
                }
            }

        print(permisos)

        Modulos_permisos.objects.update_or_create(
            empleado=usuario,
            defaults={'permisos': permisos}
        )

    contexto = {
        'modulos': modulos,
        'trabajadores_sin_permisos': trabajadores_sin_permisos
    }

    return render(request, 'views/modulos_permisos.html', contexto)


