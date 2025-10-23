from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings

from .models import Pago, EstadoPago, CuentaCobro
from registroUsu.models import Contrato

# ----------------------------------------
# Registrar un pago (solo inquilino)
# ----------------------------------------
@login_required
def lista_pagos(request):
    user = request.user
    profile = user.profile

    if profile.tipo_usuario != 'INQUILINO':
        messages.error(request, "Esta sección es solo para inquilinos.")
        return redirect('dashboard')

    # Contratos del inquilino
    contratos = Contrato.objects.filter(inquilino_documento=profile.documento_identidad)
    cuentas = CuentaCobro.objects.filter(contrato__in=contratos)
    pagos = Pago.objects.filter(cuenta_cobro__in=cuentas, inquilino=user)

    if request.method == 'POST':
        cuenta_id = request.POST.get('cuenta_cobro')
        monto = request.POST.get('monto')
        fecha_pago = request.POST.get('fecha_pago')

        cuenta = CuentaCobro.objects.get(id=cuenta_id)
        pago = Pago.objects.create(
            cuenta_cobro=cuenta,
            inquilino=user,
            valor_pagado=monto,
            fecha_pago=fecha_pago,
            estado=EstadoPago.PENDIENTE,
        )

        cuenta.actualizar_estado()
        enviar_notificacion_propietario(pago)

        messages.success(request, "Gracias, tu pago ha sido registrado correctamente.")
        return redirect('lista_pagos')

    context = {
        'cuentas': cuentas,
        'pagos': pagos
    }
    return render(request, 'lista_pagos.html', context)


# ----------------------------------------
# Vista principal de pagos del inquilino con alertas
# ----------------------------------------
@login_required
def pagos_inquilino(request):
    user = request.user
    profile = user.profile

    if profile.tipo_usuario != 'INQUILINO':
        messages.error(request, "Esta sección es solo para inquilinos.")
        return redirect('pagos_inquilino')

    pagos = Pago.objects.filter(inquilino=user).select_related('cuenta_cobro', 'cuenta_cobro__contrato')
    hoy = timezone.now().date()

    # Calcular alertas según la fecha de pago
    for pago in pagos:
        dias_restantes = (pago.fecha_pago - hoy).days
        if dias_restantes == 5:
            pago.alerta = "Faltan 5 días para pagar"
        elif dias_restantes == 0:
            pago.alerta = "¡Hoy es el día de pago!"
        elif 0 > dias_restantes >= -10:
            pago.alerta = "Plazo de 10 días para completar el pago"
        elif dias_restantes < -10:
            pago.alerta = "Pago vencido, será reportado"

    context = {
        'pagos': pagos,
    }
    return render(request, 'pagosUsu.html', context)


# ----------------------------------------
# Marcar pago como pagado (solo el propio inquilino)
# ----------------------------------------
@login_required
def marcar_pagado(request, pago_id):
    pago = get_object_or_404(Pago, id=pago_id, inquilino=request.user)
    pago.marcar_pagado()
    messages.success(request, f"El pago #{pago.id} fue marcado como PAGADO.")
    return redirect('pagos_inquilino')


# ----------------------------------------
# Función para enviar notificación al propietario
# ----------------------------------------
def enviar_notificacion_propietario(pago):
    propietario = pago.cuenta_cobro.contrato.usuario_creador
    subject = f"Pago pendiente registrado por {pago.inquilino.first_name}"
    message = f"""
Hola {propietario.first_name},

El inquilino {pago.inquilino.first_name} {pago.inquilino.last_name} registró un pago pendiente.

Detalles:
- Contrato: {pago.cuenta_cobro.contrato}
- Monto: {pago.valor_pagado}
- Fecha de pago: {pago.fecha_pago}

Revisa tu panel de pagos pendientes para más información.
"""
    send_mail(subject, message, settings.EMAIL_HOST_USER, [propietario.email])
