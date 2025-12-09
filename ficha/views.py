from django.shortcuts import render, redirect, get_object_or_404
from .forms import FichaForm
from .models import *

# Create your views here.
def principal(request):
    return render(request, 'ficha/principal.html')

def fichas_lista(request):
    fichas = Ficha.objects.all().order_by('apellidos', 'nombre')
    return render(request, 'ficha/fichas_lista.html', {'fichas': fichas})

def ficha_crear(request):
    if request.method == 'POST':
        form = FichaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('fichas_lista')
    else:
        form = FichaForm()
    estado = 'crear'
    return render(request, 'ficha/ficha_form.html', {'form': form, 'estado': estado})

def ficha_editar(request, pk):
    ficha = get_object_or_404(Ficha, pk=pk)
    if request.method == 'POST':
        form = FichaForm(request.POST, request.FILES, instance=ficha)
        if form.is_valid():
            form.save()
            return redirect('fichas_lista')
    else:
        form = FichaForm(instance=ficha)
    estado = 'editar'
    return render(request, 'ficha/ficha_form.html', {'form': form, 'estado': estado})

def ficha_detalle(request, pk):
    ficha = get_object_or_404(Ficha, pk=pk)
    return render(request, 'ficha/ficha_detalle.html', {'ficha': ficha})

def ficha_eliminar(request, pk):
    ficha = get_object_or_404(Ficha, pk=pk)
    if request.method == 'POST':
        ficha.delete()
        return redirect('fichas_lista')
    return render(request, 'ficha/ficha_eliminar.html', {'ficha': ficha})
