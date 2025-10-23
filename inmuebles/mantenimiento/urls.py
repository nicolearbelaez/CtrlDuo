from django.urls import path
from . import views

urlpatterns = [
    path('mantenimientos/', views.listar_mantenimientos, name='listar_mantenimientos'),
    path('mantenimiento/<int:id>/', views.detalle_mantenimiento, name='detalle_mantenimiento'),
    path('mantenimiento/crear/', views.crear_mantenimiento, name='crear_mantenimiento'),
    path('mensajes/', views.listar_mensajes, name='listar_mensajes'),
    path('mensaje/crear/', views.crear_mensaje, name='crear_mensaje'),
]

