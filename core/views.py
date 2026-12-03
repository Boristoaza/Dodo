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


def main_view(request):

    usuario = User.objects.filter(username=request.user).get()
    modulo_permiso = Modulos_permisos.objects.filter(empleado=usuario)

    contexto = {'modulo_permiso':modulo_permiso} 
     
    if not request.user.is_authenticated:
        return redirect('usuarios:login')
    return render(request, 'main.html',contexto)

# @login_required
# def aplicaciones_view(request):

#     return render(request,'aplicaciones_panel.html')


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

