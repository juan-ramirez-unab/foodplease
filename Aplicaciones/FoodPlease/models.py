from django.db import models

# Create your models here.


class Producto(models.Model):
    id_producto=models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=100)
    descripcion = models.CharField(max_length=1000)
    precio=models.IntegerField()
    
class Cliente(models.Model):
    id_cliente= models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=100)
    direccion_despacho=models.CharField(max_length=1000)
    
class Repartidor(models.Model):
    id_repartidor= models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=100)
    

class Locales(models.Model):
    id_local= models.AutoField(primary_key=True)
    nombre=models.CharField(max_length=100)
    direccion_local=models.CharField(max_length=1000)

class ListaProductosPedido(models.Model):
    id_lista_productos_pedidos = models.AutoField(primary_key=True)
    id_pedido= models.IntegerField(null=True, blank=True)
    id_producto=models.IntegerField()
    id_cliente=models.IntegerField()
    
class Pedido(models.Model):
    id_pedido= models.AutoField(primary_key=True)
    id_local=models.IntegerField()
    id_cliente=models.IntegerField()
    id_repartidor=models.IntegerField()
   
    direccion_local=models.CharField(max_length=1000)
    direccion_despacho=models.CharField(max_length=1000)
    
    entregado=models.IntegerField()
    
    def __str__(self):
        return self.id_pedido
    

    
