from django.db import models
from django.contrib.auth.models import User
from registroInmu.models import Inmueble
from registroUsu.models import Contrato

# Estado de los pagos
class EstadoPago(models.TextChoices):
    PENDIENTE = 'PENDIENTE', 'Pendiente'
    PAGADO = 'PAGADO', 'Pagado'

# Cuenta de cobro
class CuentaCobro(models.Model):
    contrato = models.ForeignKey(Contrato, on_delete=models.CASCADE, related_name='cuentas')
    monto = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    fecha_limite = models.DateField(null=True, blank=True)
    
    def actualizar_estado(self):
        pagos_pendientes = self.pagos.filter(estado=EstadoPago.PENDIENTE).exists()
        if pagos_pendientes:
            self.estado = EstadoPago.PENDIENTE
        else:
            self.estado = EstadoPago.PAGADO
        self.save()

# Pago
class Pago(models.Model):
    cuenta_cobro = models.ForeignKey(CuentaCobro, on_delete=models.CASCADE, related_name='pagos')
    inquilino = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    valor_pagado = models.DecimalField(max_digits=12, decimal_places=2)
    fecha_pago = models.DateField()
    estado = models.CharField(max_length=20, choices=EstadoPago.choices, default=EstadoPago.PENDIENTE)

    def marcar_pagado(self):
        self.estado = EstadoPago.PAGADO
        self.save()
        self.cuenta_cobro.actualizar_estado()
