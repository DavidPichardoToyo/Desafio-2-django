from .views import lista_empleados
from django.urls import path
from django.contrib import admin


urlpatterns = [
    path("admin/", admin.site.urls),
    path("lista/", lista_empleados, name="lista"),
]
