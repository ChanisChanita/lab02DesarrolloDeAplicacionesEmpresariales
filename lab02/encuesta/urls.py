from django.urls import path
from . import views

app_name = 'encuesta'

urlpatterns = [
    # Formulario principal
    path('', views.index, name='index'),
    path('enviar', views.enviar, name='enviar'),

    # TAREA: operaciones
    path('operacion/', views.operacion, name='operacion'),
    path('operacion/resultado', views.resultado_operacion, name='resultado_operacion'),

    # TAREA: cilindro
    path('cilindro/', views.cilindro, name='cilindro'),
    path('cilindro/resultado', views.resultado_cilindro, name='resultado_cilindro'),
]
