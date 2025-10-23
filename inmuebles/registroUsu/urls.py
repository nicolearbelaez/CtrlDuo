from django.urls import path
from . import views

urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('perfil/', views.perfil, name='perfil'),
    path('panel_propietario/', views.panel_propietario, name='panel_propietario'),
    path('panel_inquilino/', views.panel_inquilino, name='panel_inquilino'),
]
