from django.shortcuts import render, get_object_or_404, redirect
from .models import Mantenimiento, Mensaje
from registroUsu.models import Contrato, Profile
from django.contrib.auth.decorators import login_required

@login_required
def listar_mantenimientos(request):
    profile = request.user.profile
    if profile.tipo_usuario == 'PROPIETARIO':
        mantenimientos = Mantenimiento.objects.filter(contrato__usuario_creador=request.user)
    else:
        mantenimientos = Mantenimiento.objects.filter(contrato__inquilino_documento=profile.documento_identidad)
    return render(request, 'listar_mantenimiento.html', {'mantenimientos': mantenimientos})

@login_required
def detalle_mantenimiento(request, id):
    mantenimiento = get_object_or_404(Mantenimiento, id=id)
    return render(request, 'detalle_mantenimiento.html', {'mantenimiento': mantenimiento})

@login_required
def crear_mantenimiento(request):
    if request.method == 'POST':
        contrato_id = request.POST['contrato']
        descripcion = request.POST['descripcion']
        contrato = get_object_or_404(Contrato, id=contrato_id)
        Mantenimiento.objects.create(contrato=contrato, descripcion=descripcion)
        return redirect('listar_mantenimientos')
    contratos = Contrato.objects.all()  # Filtrar según usuario si quieres
    return render(request, 'crear_mantenimiento.html', {'contratos': contratos})

@login_required
def listar_mensajes(request):
    profile = request.user.profile
    mensajes = Mensaje.objects.filter(destinatario=profile)
    return render(request, 'listar_mensajes.html', {'mensajes': mensajes})

@login_required
def crear_mensaje(request):
    if request.method == 'POST':
        destinatario_id = request.POST['destinatario']
        mensaje_texto = request.POST['mensaje']
        destinatario = get_object_or_404(Profile, id=destinatario_id)
        Mensaje.objects.create(
            remitente=request.user.profile,
            destinatario=destinatario,
            mensaje=mensaje_texto
        )
        return redirect('listar_mensajes')
    usuarios = Profile.objects.exclude(user=request.user)
    return render(request, 'crear_mensaje.html', {'usuarios': usuarios})
