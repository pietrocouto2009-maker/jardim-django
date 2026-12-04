from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .forms import PlantaForm
from .models import Planta


def home(request):
    visitas = request.session.get('visitas', 0) + 1
    request.session['visitas'] = visitas
    plantas = Planta.objects.all()
    return render(request, 'plantas/home.html', {
        'plantas': plantas,
        'visitas': visitas,
    })


def detalhe(request, planta_id):
    planta = get_object_or_404(Planta, id=planta_id)
    return render(request, 'plantas/detalhe.html', {'planta': planta})


@require_POST
def regar(request, planta_id):
    planta = get_object_or_404(Planta, id=planta_id)
    planta.regas += 1
    planta.save()
    return redirect('detalhe', planta_id=planta.id)


def cadastrar(request):
    if request.method == 'POST':
        form = PlantaForm(request.POST)
        if form.is_valid():
            planta = form.save()
            return redirect('detalhe', planta_id=planta.id)
    else:
        form = PlantaForm()
    return render(request, 'plantas/cadastrar.html', {'form': form})
