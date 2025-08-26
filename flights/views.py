from django.shortcuts import render, redirect
from .models import Flight
from django import forms

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['nombre', 'tipo', 'precio']
        widgets = {
            'tipo': forms.Select(choices=Flight.TIPO_CHOICES)
        }

def index(request):
    return render(request, 'flights/index.html')

def registrar_vuelo(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_vuelos')
    else:
        form = FlightForm()
    return render(request, 'flights/registrar.html', {'form': form})

def listar_vuelos(request):
    vuelos = Flight.objects.all().order_by('precio')
    return render(request, 'flights/listar.html', {'vuelos': vuelos})

def estadisticas_vuelos(request):
    nacionales = Flight.objects.filter(tipo='Nacional')
    internacionales = Flight.objects.filter(tipo='Internacional')
    promedio_nacional = nacionales.aggregate(models.Avg('precio'))['precio__avg'] or 0
    return render(request, 'flights/estadisticas.html', {
        'nacionales': nacionales.count(),
        'internacionales': internacionales.count(),
        'promedio_nacional': promedio_nacional,
    })
