from django.contrib import admin

from Aplicaciones.FoodPlease.models import Producto, Cliente, Repartidor,Locales,ListaProductosPedido,Pedido

# Register your models here.
admin.site.register(Producto)
admin.site.register(Cliente)
admin.site.register(Repartidor)
admin.site.register(Locales)
admin.site.register(ListaProductosPedido)
admin.site.register(Pedido)