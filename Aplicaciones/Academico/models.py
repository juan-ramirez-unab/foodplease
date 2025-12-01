from django.db import models

class Cursos(models.Model):
    codigo= models.CharField(primary_key=True,max_length=10)
    nombre=models.CharField(max_length=100)
    valor=models.IntegerField()
    
