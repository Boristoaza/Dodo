from django.shortcuts import render
from .models import Producto,Lote
from django.contrib.auth.models import User
from empresas.models import Empresas , Sucursales

def productos(request):
    return render(request,'productos.html')




from django.db import transaction

def registrar_productos(request):

    usuario = request.user

    # Obtener empresa del usuario
    if hasattr(usuario, 'empresa'):
        empresa = usuario.empresa
    elif hasattr(usuario, 'empleado'):
        empresa = usuario.empleado.empresa
    else:
        empresa = None

    if not empresa:
        return render(request, 'forms/registrar_productos.html')

    # Obtener sucursal de la empresa
    sucursal = Sucursales.objects.filter(
        empresa=empresa
    ).first()

    if not sucursal:
        return render(request, 'forms/registrar_productos.html')

    if request.method == 'POST':

        nombre_producto = request.POST.get('nombre_producto')
        codigo_barras = request.POST.get('codigo_barras')
        laboratorio = request.POST.get('laboratorio')
        categoria = request.POST.get('categoria')
        descripcion = request.POST.get('descripcion')
        principio_activo = request.POST.get('principio_activo')
        concentracion = request.POST.get('concentracion')
        forma_farmaceutica = request.POST.get('forma_farmaceutica')
        via_administracion = request.POST.get('via_administracion')
        requiere_receta = request.POST.get('requiere_receta')

        pastillas_por_blister = request.POST.get('pastillas_por_blister')
        blisteres_por_caja = request.POST.get('blisteres_por_caja')
        pastillas_por_caja = request.POST.get('pastillas_por_caja')

        costo_caja = request.POST.get('costo_caja')
        costo_blister = request.POST.get('costo_blister')
        costo_pastilla = request.POST.get('costo_pastilla')

        precio_caja = request.POST.get('precio_caja')
        precio_blister = request.POST.get('precio_blister')
        precio_pastilla = request.POST.get('precio_pastilla')

        numero_lote = request.POST.get('numero_lote')
        fecha_fabricacion = request.POST.get('fecha_fabricacion')
        fecha_caducidad = request.POST.get('fecha_caducidad')

        stock_cajas = request.POST.get('stock_cajas')
        stock_blisteres = request.POST.get('stock_blisteres')
        stock_pastillas = request.POST.get('stock_pastillas')

        imagen_medicamento = request.FILES.get('imagen')

        with transaction.atomic():

            guardar_producto = Producto.objects.create(
                usuario=usuario,
                empresa=empresa,
                sucursal=sucursal,
                nombre_producto=nombre_producto,
                codigo_barras=codigo_barras,
                laboratorio=laboratorio,
                categoria=categoria,
                descripcion=descripcion,
                principio_activo=principio_activo,
                concentracion=concentracion,
                forma_farmaceutica=forma_farmaceutica,
                via_administracion=via_administracion,
                requiere_receta=requiere_receta == 'on',
                pastillas_por_blister=pastillas_por_blister or 1,
                blisteres_por_caja=blisteres_por_caja or 1,
                pastillas_por_caja=pastillas_por_caja or 1,
                precio_caja=precio_caja or 0,
                precio_blister=precio_blister or 0,
                precio_pastilla=precio_pastilla or 0,
                imagen=imagen_medicamento,
            )

            guardar_lote = Lote.objects.create(
                usuario=usuario,
                empresa=empresa,
                sucursal=sucursal,
                producto=guardar_producto,
                numero_lote=numero_lote,
                fecha_fabricacion=fecha_fabricacion or None,
                fecha_caducidad=fecha_caducidad,
                costo_caja=costo_caja or 0,
                costo_blister=costo_blister or 0,
                costo_pastilla=costo_pastilla or 0,
                stock_cajas=stock_cajas or 0,
                stock_blisteres=stock_blisteres or 0,
                stock_pastillas=stock_pastillas or 0,
            )

    return render(request, 'forms/registrar_productos.html')


def listar_productos(request):
    productos = Producto.objects.prefetch_related('lotes').all()

    contexto = {
        'productos': productos
    }

    return render(request, 'listar_productos.html', contexto)