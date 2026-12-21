from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
# from .models import Empresas
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import logout
# from usuarios.models import Cargos_laborales , Roles , Usuarios_roles
from usuarios.models import Modulos_permisos
import json
from django.http import JsonResponse


# def main_view(request):

#     usuario = User.objects.filter(username=request.user).get()
#     modulo_permiso = Modulos_permisos.objects.filter(empleado=usuario).get()

#     x = modulo_permiso.permisos

#     modulos_activos = []
    
#     if x['inventario'] and x['inventario']['activo'] == True:
#         modulos_activos.append('inventario')
#     if x['productos'] and x['productos']['activo'] == True:
#         modulos_activos.append('productos')
#     if x['proveedores'] and x['proveedores']['activo'] == True:
#         modulos_activos.append('proveedores')
#     if x['compras'] and x['compras']['activo'] == True:
#         modulos_activos.append('productos')
#     if x['ventas'] and x['ventas']['activo'] == True:
#         modulos_activos.append('ventas')
#     if x['facturacion'] and x['facturacion']['activo'] == True:
#         modulos_activos.append('ventas')
#     if x['empresa'] and x['empresa']['activo'] == True:
#         modulos_activos.append('ventas')

  
#     contexto = {'modulo_permiso':modulo_permiso , 'modulos_activos':modulos_activos} 
     
#     if not request.user.is_authenticated:
#         return redirect('usuarios:login')
#     return render(request, 'main.html',contexto)

def main_view(request):
    if not request.user.is_authenticated:
        return redirect('usuarios:login')

    usuario = request.user

    modulo_permiso = Modulos_permisos.objects.filter(empleado=usuario).first()
    modulo_permiso2 = Modulos_permisos.objects.filter(empleado=usuario).values()

    print(type(modulo_permiso2))


    if not modulo_permiso:
        contexto = {
            'modulo_permiso': None,
            'modulos_activos': []
        }
        return render(request, 'main.html', contexto)

    x = modulo_permiso.permisos

    modulos_activos = []

    if x.get('inventario', {}).get('activo') == True:
        modulos_activos.append('inventario')

    if x.get('productos', {}).get('activo') == True:
        modulos_activos.append('productos')

    if x.get('proveedores', {}).get('activo') == True:
        modulos_activos.append('proveedores')

    if x.get('compras', {}).get('activo') == True:
        modulos_activos.append('compras')

    if x.get('ventas', {}).get('activo') == True:
        modulos_activos.append('ventas')

    if x.get('facturacion', {}).get('activo') == True:
        modulos_activos.append('facturacion')

    if x.get('empresa', {}).get('activo') == True:
        modulos_activos.append('empresa')

    contexto = {
        'modulo_permiso': modulo_permiso,
        'modulos_activos': modulos_activos
    }

    return render(request, 'main.html', contexto)

def dashboard_view(request):
    return render(request,'panel_control.html')

def panel_empresa(request):
    return render(request,'panel_empresa.html')

def panel_empleado(request):
    return render(request,'panel_empleado.html')

@login_required
def registrar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        username = request.POST.get('username')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        contrasenia = request.POST.get('contrasenia')

        nombre_empresa = request.POST.get('nombre_empresa')
        ruc = request.POST.get('ruc')
        correo_empresa = request.POST.get('correo_empresa')
        telefono_empresa = request.POST.get('telefono_empresa')
        ciudad = request.POST.get('ciudad')
        direccion = request.POST.get('direccion')
        actividad = request.POST.get('actividad')

        nombre_usuario = User.objects.filter(username=username).exists()

        if not nombre_usuario:
            crear_cliente = User.objects.create_user(
                username=username,
                first_name=nombre,
                last_name=apellido,
                email=correo,
                password=contrasenia
            )

            crear_empresa = Empresas.objects.create(
                usuario=crear_cliente,
                nombre_empresa=nombre_empresa,
                ruc=ruc,
                correo_empresa=correo_empresa,
                telefono_empresa=telefono_empresa,
                ciudad=ciudad,
                direccion=direccion,
                actividad=actividad
            )

    return render(request, 'registro_cliente.html')

def logout_view(request):
    logout(request)
    return redirect('login.html')

