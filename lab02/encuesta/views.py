from django.shortcuts import render, redirect
import math

# -------- Formulario básico --------
def index(request):
    context = {'titulo': 'Formulario'}
    return render(request, 'encuesta/formulario.html', context)

def enviar(request):
    context = {
        'titulo': "Respuesta",
        'nombre': request.POST.get('nombre', ''),
        'clave': request.POST.get('password', ''),
        'educacion': request.POST.get('educacion', ''),
        'nacionalidad': request.POST.get('nacionalidad', ''),
        'idiomas': request.POST.getlist('idiomas'),
        'correo': request.POST.get('email', ''),
        'website': request.POST.get('sitioweb', ''),
    }
    return render(request, 'encuesta/respuesta.html', context)

# -------- TAREA: Operaciones --------
def operacion(request):
    return render(request, 'encuesta/operaciones.html')

def resultado_operacion(request):
    if request.method != 'POST':
        return redirect('encuesta:operacion')

    a = float(request.POST.get('num1', 0))
    b = float(request.POST.get('num2', 0))
    op = request.POST.get('operacion')

    if op == 'suma':
        res, signo, nombre = a + b, '+', 'suma'
    elif op == 'resta':
        res, signo, nombre = a - b, '−', 'resta'
    elif op == 'multiplicacion':
        res, signo, nombre = a * b, '×', 'multiplicación'
    else:
        res, signo, nombre = None, '?', 'operación inválida'

    return render(
        request, 'encuesta/resultado_operacion.html',
        {'a': a, 'b': b, 'resultado': res, 'signo': signo, 'operacion': nombre}
    )

# -------- TAREA: Cilindro (decimales) --------
def cilindro(request):
    return render(request, 'encuesta/cilindro.html')

def resultado_cilindro(request):
    if request.method != 'POST':
        return redirect('encuesta:cilindro')

    d = float(request.POST.get('diametro', 0))  # diámetro en m
    h = float(request.POST.get('altura', 0))    # altura en m
    r = d / 2.0
    volumen = math.pi * (r ** 2) * h           # V = π * r² * h

    return render(
        request, 'encuesta/resultado_cilindro.html',
        {'diametro': d, 'altura': h, 'volumen': volumen}
    )
