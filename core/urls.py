from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.main_view, name='main'),
    path('panel_control/',views.dashboard_view, name='dashboard'),
    path('panel_empresa/',views.panel_empresa , name='panel_control'),
    path('panel_empleado/',views.panel_empleado , name='panel_empleado'),
    # path('', views.aplicaciones_view, name='aplicaiones'),
]
