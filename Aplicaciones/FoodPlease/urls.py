from django.urls import path
from . import views

urlpatterns=[
    path("",views.home),
    
    #cliente
    path("cliente/",views.clienteHome),
    path("cliente/registrar/",views.registrarCliente),
    path("cliente/edicion/<id_cliente>",views.edicionCliente),
    path("cliente/edicion/actualizar/",views.actualizarCliente),
    path("cliente/eliminar/<id_cliente>",views.eliminarCliente),


    #local
    path("local/",views.localHome),
    path("local/registrar/",views.registrarLocal),
    path("local/edicion/<id_local>",views.edicionLocal),
    path("local/edicion/actualizar/",views.actualizarLocal),
    path("local/eliminar/<id_local>",views.eliminarLocal),
   
    #producto
    path("producto/",views.productoHome),
    path("producto/registrar/",views.registrarProducto),
    path("producto/edicion/<id_producto>",views.edicionProducto),
    path("producto/edicion/actualizar/",views.actualizarProducto),
    path("producto/eliminar/<id_producto>",views.eliminarProducto),
    
    #pedidos
    path("pedidos",views.pedidoHome),
    path("pedidos/hacerPedido",views.hacerPedido),
    path("pedidos/registrar/",views.registrarPedido),
    path("pedidos/entregar/<id_pedido>",views.entregarPedido),
    path("pedidos/eliminar/<id_pedido>",views.eliminarPedido),
    path("pedidos/listaProductos/<id_pedido>",views.listarProductos),
    
    
]