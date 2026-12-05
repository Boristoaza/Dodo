
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction, IntegrityError
from empresas.models import Empresas
from usuarios.models import Roles_usuario

def administracion_view(request):
    return render(request, 'views/administracion.html')


def crear_cliente(request):
    roles_usuario = Roles_usuario.objects.all()
    contexto = {'roles':roles_usuario}
    if request.method == 'POST':

        # DATOS DEL CLIENTE
        nombre_usuario = request.POST.get('username')
        correo_usuario = request.POST.get('correo_usuario')
        constrasenia = request.POST.get('contrasenia')

        # DATOS DE LA EMPRESA
        nombre_empresa = request.POST.get('nombre_empresa')
        ruc = request.POST.get('ruc')
        correo_empresa = request.POST.get('correo_empresa')
        telefono_empresa = request.POST.get('telefono_empresa')
        ciudad = request.POST.get('ciudad')
        direccion = request.POST.get('direccion')
        actividad = request.POST.get('actividad')

        if not all([
            nombre_usuario,
            correo_usuario,
            constrasenia,
            nombre_empresa,
            ruc,
            correo_empresa,
            telefono_empresa,
            ciudad,
            direccion,
            actividad
        ]):
            messages.error(request, 'Todos los campos son obligatorios.')
            return render(request, 'forms/registrar_cliente.html')

        try:

            with transaction.atomic():

                # CREAR USUARIO
                crear_cliente = User.objects.create_user(
                    username=nombre_usuario,
                    email=correo_usuario,
                    password=constrasenia
                )

                # CREAR EMPRESA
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

            messages.success(
                request,
                'Cliente y empresa registrados correctamente.'
            )

            return redirect('administracion:administracion')

        except IntegrityError:
            messages.error(
                request,
                'El usuario, correo o RUC ya se encuentra registrado.'
            )

        except Exception as e:
            messages.error(
                request,
                f'Error al registrar el cliente: {e}'
            )
     
    return render(request, 'forms/registrar_cliente.html',contexto)
