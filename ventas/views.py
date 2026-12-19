from django.shortcuts import render
from productos.models import Producto
from empresas.models import Empresas , Sucursales , Empleados
from django.contrib.auth.models import User
# Create your views here.
def punto_venta_view(request):

    empleado = Empleados.objects.get(usuario=request.user)

    productos = Producto.objects.filter(
        empresa=empleado.empresa,
        sucursal=empleado.sucursal,
        estado=True
    )

    print(empleado,productos)

    contexto = {'productos':productos}
    
    return render(request,'punto_ventas.html', contexto)