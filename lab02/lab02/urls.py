from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('encuesta/', include('encuesta.urls')),
    # Redirige la raíz al formulario
    path('', RedirectView.as_view(pattern_name='encuesta:index', permanent=False)),
]
