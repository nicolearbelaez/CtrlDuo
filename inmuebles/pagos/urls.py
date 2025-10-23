from django.urls import path
from . import views

urlpatterns = [
    path('lista_pagos/', views.lista_pagos, name='lista_pagos'),
    path('marcar-pagado/<int:pago_id>/', views.marcar_pagado, name='marcar_pagado'),
    path('mis-pagos/', views.pagos_inquilino, name='pagos_inquilino'),
]
