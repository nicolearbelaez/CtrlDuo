from django.urls import path
from . import views

urlpatterns = [
    path('registrar/', views.registrar_inmueble, name='registrar_inmueble'),
    path('listar/', views.listar_inmuebles, name='listar_inmuebles'),
    path('inmuebles/<int:pk>/', views.detalle_inmueble, name='detalle_inmueble'),
]
