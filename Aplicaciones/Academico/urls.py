from django.urls import path
from . import views

urlpatterns=[
    path("",views.home),
    path("registrarCurso/",views.registrarCurso),
    path("eliminar/<codigo>",views.eliminar),
    path("edicion/<codigo>",views.edicion),
    path("actualizar/",views.actualizar)
]