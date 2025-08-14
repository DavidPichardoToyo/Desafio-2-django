from django.shortcuts import render

# Create your views here.
def lista_empleados(request):
    empleados = [
        "Ana González",
        "Bruno Pérez",
        "Carla Soto",
        "Diego Rivas",
        "Elena Muñoz",
    ]

    return render(request, "lista.html", {"empleados": empleados})