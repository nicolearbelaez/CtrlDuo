from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegistroUsuarioForm
from registroInmu.models import Inmueble
from registroUsu.models import Contrato
from mantenimiento.models import Mantenimiento

# ---------------------------
# Registro de usuario
# ---------------------------
def registro(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            tipo = form.cleaned_data.get('tipo_usuario')
            messages.success(request, f'¡Cuenta creada exitosamente para {username} como {tipo}!')
            login(request, user)
            return redirect('login')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'registroUsu.html', {'form': form})

# ---------------------------
# Login
# ---------------------------
def iniciar_sesion(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.first_name}!')

            # Validar el tipo de usuario desde su perfil
            if hasattr(user, 'profile'):
                if user.profile.tipo_usuario == 'PROPIETARIO':
                    return redirect('panel_propietario')
                elif user.profile.tipo_usuario == 'INQUILINO':
                    return redirect('panel_inquilino')
                else:
                    messages.warning(request, 'Tu perfil no tiene un tipo de usuario definido.')
                    return redirect('login')
            else:
                messages.error(request, 'Tu cuenta no tiene un perfil asociado.')
                return redirect('login')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'login.html')
# ---------------------------
# Logout
# ---------------------------
@login_required
def cerrar_sesion(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión correctamente.')
    return redirect('login')

# ---------------------------
# Dashboard según rol
# ---------------------------
@login_required
def dashboard(request):
    profile = request.user.profile
    if profile.tipo_usuario == 'PROPIETARIO':
        return redirect('panel_propietario')
    else:
        return redirect('panel_inquilino')

# ---------------------------
# Panel Propietario
# ---------------------------
@login_required
def panel_propietario(request):
    profile = request.user.profile
    inmuebles = Inmueble.objects.filter(propietario=request.user)
    contratos = Contrato.objects.filter(usuario_creador=request.user)
    mantenimientos = Mantenimiento.objects.filter(contrato__usuario_creador=request.user)
    
    context = {
        'nombre': request.user.first_name or request.user.username,
        'tipo_usuario': profile.tipo_usuario,
        'inmuebles': inmuebles,
        'contratos': contratos,
        'mantenimientos': mantenimientos,
    }
    return render(request, 'panel.html', context)


@login_required
def panel_inquilino(request):
    profile = request.user.profile
    contratos = Contrato.objects.filter(inquilino_documento=profile.documento_identidad)
    mantenimientos = Mantenimiento.objects.filter(contrato__in=contratos)
    
    context = {
        'nombre': request.user.first_name or request.user.username,
        'tipo_usuario': profile.tipo_usuario,
        'contratos': contratos,
        'mantenimientos': mantenimientos,
    }
    return render(request, 'panel_inquilino.html', context)


# ---------------------------
# Perfil de usuario
# ---------------------------
@login_required
def perfil(request):
    return render(request, 'perfil.html')

# ---------------------------
# Home (base)
# ---------------------------
@login_required
def home(request):
    return render(request, 'base.html')

