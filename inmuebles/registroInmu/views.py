from django.shortcuts import render, redirect, get_object_or_404
from .models import Inmueble
from .forms import InmuebleForm
# Create your views here.

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages  

@login_required
def registrar_inmueble(request):
    if request.method == 'POST':
        form = InmuebleForm(request.POST, request.FILES)
        if form.is_valid():
            inmueble = form.save(commit=False)
            if hasattr(inmueble, 'propietario'):
                inmueble.propietario = request.user
            inmueble.save()
            messages.success(request, 'Inmueble creado correctamente.')
            return redirect('listar_inmuebles')
    else:
        form = InmuebleForm()
    return render(request, 'registro.html', {'form': form})


def listar_inmuebles(request):
    tipo = request.GET.get('tipo')
    ciudad = request.GET.get('ciudad')

    inmuebles = Inmueble.objects.all().order_by('-id')
    if tipo:
        if tipo == 'OTRA':
            inmuebles = inmuebles.filter(tipo='OTRA')
        else:
            inmuebles = inmuebles.filter(tipo=tipo)
    if ciudad:
        inmuebles = inmuebles.filter(ciudad=ciudad)

    ciudades = Inmueble.objects.values_list('ciudad', flat=True).distinct()

    conteo_tipos = {
        'TERRENO': Inmueble.objects.filter(tipo='TERRENO').count(),
        'CASA': Inmueble.objects.filter(tipo='CASA').count(),
        'EDIFICIO': Inmueble.objects.filter(tipo='EDIFICIO').count(),
        'APARTAMENTO': Inmueble.objects.filter(tipo='APARTAMENTO').count(),
        'LOCAL': Inmueble.objects.filter(tipo='LOCAL').count(),
        'OTRA': Inmueble.objects.filter(tipo='OTRA').count(),
    }

    return render(request, 'listarInmuebles.html', {
        'inmuebles': inmuebles,
        'tipo_seleccionado': tipo,
        'ciudad_seleccionada': ciudad,
        'conteo_tipos': conteo_tipos,
        'ciudades': ciudades,
    })


def detalle_inmueble(request, pk):
    inmueble = get_object_or_404(Inmueble, pk=pk)
    return render(request, 'detalle_inmueble.html', {'inmueble': inmueble})