from django.shortcuts import render,redirect
from .models import Cursos
# Create your views here.

def home(request):
    cursos = Cursos.objects.all()
    print(cursos)
    return render(request,"gestionCursos.html",{"cursos":cursos})

def registrarCurso(request):
    codigo= request.POST["codigo"]
    nombre= request.POST["nombre"]
    valor= request.POST["valor"]
    
    curso = Cursos.objects.create(codigo=codigo,nombre=nombre,valor=valor)
    
    return redirect("/academico")

def actualizar(request):
    codigo= request.POST["codigo"]
    nombre= request.POST["nombre"]
    valor= request.POST["valor"]
    
    curso = Cursos.objects.get(codigo=codigo)
    curso.nombre = nombre
    curso.valor = valor
    
    curso.save() 
    return redirect("/academico")


def edicion(request,codigo):
 
    curso = Cursos.objects.get(codigo=codigo)

    return render(request,"edicion.html",{"curso":curso})

def eliminar(request,codigo):
 
    curso = Cursos.objects.get(codigo=codigo)
    curso.delete() 
    return redirect("/academico")