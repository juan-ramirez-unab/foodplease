from django.shortcuts import render, redirect
from .models import Cliente,Locales, Producto, Pedido, ListaProductosPedido,Repartidor
# Create your views here.

FOODPLEASE_CLIENTE_BASE_PATH="/foodPlease/cliente"
FOODPLEASE_LOCAL_BASE_PATH="/foodPlease/local"
FOODPLEASE_PRODUCTO_BASE_PATH="/foodPlease/producto"
FOODPLEASE_PEDIDOS_BASE_PATH="/foodPlease/pedidos"
def home(request):
   
    return render(request,"food_please_index.html",{"title":"FoodPlease home app"})



#Cliente
def clienteHome(request):
    clientes = Cliente.objects.all()
    return render(request,"cliente/cliente.html",{"clientes":clientes,"title":"FoodPlease home clientes"})


def registrarCliente(request):
    
    nombre= request.POST["nombre"]
    direccion_despacho= request.POST["direccion_despacho"]
    
    cliente = Cliente.objects.create(nombre=nombre,direccion_despacho=direccion_despacho)
    
    return redirect(FOODPLEASE_CLIENTE_BASE_PATH)

def actualizarCliente(request):
    id_cliente= request.POST["id_cliente"]
    nombre= request.POST["nombre"]
    direccion_despacho= request.POST["direccion_despacho"]
    
    curso = Cliente.objects.get(id_cliente =id_cliente)
    curso.nombre = nombre
    curso.direccion_despacho = direccion_despacho
    
    curso.save() 
    return redirect(FOODPLEASE_CLIENTE_BASE_PATH)


def edicionCliente(request,id_cliente):
 
    cliente = Cliente.objects.get(id_cliente=id_cliente)

    return render(request,"cliente/edicionCliente.html",{"cliente":cliente,"title":"FoodPlease edicion clientes"})

def eliminarCliente(request,id_cliente):
 
    curso = Cliente.objects.get(id_cliente=id_cliente)
    curso.delete() 
    return redirect(FOODPLEASE_CLIENTE_BASE_PATH)




# Local
def localHome(request):
    locales = Locales.objects.all()
    return render(request,"local/local.html",{"locales":locales,"title":"FoodPlease home local"})


def registrarLocal(request):
    
    nombre= request.POST["nombre"]
    direccion_local= request.POST["direccion_local"]
    
    locales = Locales.objects.create(nombre=nombre,direccion_local=direccion_local)
    
    return redirect(FOODPLEASE_LOCAL_BASE_PATH)

def actualizarLocal(request):
    id_local= request.POST["id_local"]
    nombre= request.POST["nombre"]
    direccion_local= request.POST["direccion_local"]
    
    local = Locales.objects.get(id_local =id_local)
    local.nombre = nombre
    local.direccion_local = direccion_local
    
    local.save() 
    return redirect(FOODPLEASE_LOCAL_BASE_PATH)


def edicionLocal(request,id_local):
 
    local = Locales.objects.get(id_local=id_local)

    return render(request,"local/edicionLocal.html",{"local":local,"title":"FoodPlease edicion local"})

def eliminarLocal(request,id_local):
 
    locals = Locales.objects.get(id_local=id_local)
    locals.delete() 
    return redirect(FOODPLEASE_LOCAL_BASE_PATH)

# producto
def productoHome(request):
    productos = Producto.objects.all()
    return render(request,"producto/producto.html",{"productos":productos,"title":"FoodPlease home productos"})


def registrarProducto(request):
    
    nombre= request.POST["nombre"]
    descripcion= request.POST["descripcion"]
    precio= request.POST["precio"]
    
    productos = Producto.objects.create(nombre=nombre,descripcion=descripcion,precio = precio)
    
    return redirect(FOODPLEASE_PRODUCTO_BASE_PATH)

def actualizarProducto(request):
    id_producto= request.POST["id_producto"]
    nombre= request.POST["nombre"]
    descripcion= request.POST["descripcion"]
    precio= request.POST["precio"]
    
    producto = Producto.objects.get(id_producto =id_producto)
    producto.nombre = nombre
    producto.descripcion =descripcion
    producto.precio=precio
    
    producto.save() 
    return redirect(FOODPLEASE_PRODUCTO_BASE_PATH)


def edicionProducto(request,id_producto):
 
    producto = Producto.objects.get(id_producto=id_producto)

    return render(request,"producto/edicionProducto.html",{"producto":producto,"title":"FoodPlease edicion producto"})

def eliminarProducto(request,id_producto):
 
    producto = Producto.objects.get(id_producto=id_producto)
    producto.delete() 
    return redirect(FOODPLEASE_PRODUCTO_BASE_PATH)


#pedidos
def pedidoHome(request):
    # pedidos= Pedido.objects.all()
    resultados =  listarPedidos()
    return render(request,"pedidos/pedidos.html",{"pedidos":resultados,"title":"FoodPlease home pedidos"})


def registrarPedido(request):
    id_local= request.POST["id_local"]
    id_cliente = request.POST["id_cliente"]
    id_repartidor = request.POST["id_repartidor"]
    lista_productos_pedido = request.POST.getlist("productos_seleccionados")
    
    cliente = Cliente.objects.get(id_cliente = id_cliente)
    local = Locales.objects.get(id_local = id_local)
    pedido = Pedido.objects.create(
        id_local = id_local,
        id_cliente=id_cliente,
        id_repartidor = id_repartidor,
        direccion_local=local.direccion_local,
        direccion_despacho=cliente.direccion_despacho, entregado = 0)
    for id_producto in lista_productos_pedido:
        lista = ListaProductosPedido.objects.create(id_pedido = pedido.id_pedido,id_producto=id_producto,id_cliente = id_cliente)

    
    return redirect(FOODPLEASE_PEDIDOS_BASE_PATH)

def hacerPedido(request):
    clientes= Cliente.objects.all()
    productos = Producto.objects.all()
    repartidores = Repartidor.objects.all()
    locales = Locales.objects.all()
    
    return render(request,"pedidos/hacerPedido.html",{"clientes":clientes,"productos":productos,"repartidores":repartidores,"locales":locales,"title":"FoodPlease hacer pedido"})

def eliminarPedido(request,id_pedido):
 
    pedido= Pedido.objects.get(id_pedido=id_pedido)
    pedido.delete() 
    return redirect(FOODPLEASE_PEDIDOS_BASE_PATH)

def entregarPedido(request,id_pedido):
    pedido = Pedido.objects.get(id_pedido=id_pedido)
    pedido.entregado = 1
    pedido.save()
    return redirect(FOODPLEASE_PEDIDOS_BASE_PATH)
    
    
def listarPedidos():
    query = """
            SELECT 
                p.id_pedido AS id_pedido,
                l.nombre AS nombre_local,
                l.direccion_local AS direccion_origen,
                c.nombre AS nombre_cliente,
                p.direccion_despacho AS direccion_despacho,
                r.nombre AS nombre_repartidor,
                p.entregado AS entregado
            FROM FoodPlease_pedido p
            JOIN FoodPlease_locales l 
                ON p.id_local = l.id_local
            JOIN FoodPlease_cliente c
                ON p.id_cliente = c.id_cliente
            JOIN FoodPlease_repartidor r
                ON p.id_repartidor = r.id_repartidor
        """
    resultados = Pedido.objects.raw(query)
    return resultados

    
def listarProductos(request,id_pedido):

    query = """
        SELECT 
            p.id_lista_productos_pedidos AS id_lista_productos_pedidos,
            prod.id_producto,
            prod.nombre,
            prod.descripcion,
            prod.precio
        FROM FoodPlease_listaproductospedido p
        JOIN FoodPlease_producto prod
            ON p.id_producto = prod.id_producto
        WHERE p.id_pedido = %s
    """
    listaProductos =  Producto.objects.raw(query, [id_pedido])
    total = sum(p.precio for p in listaProductos)
    return   render(request,"pedidos/listaProductos.html",{"productos":listaProductos,"total":total,"title":"FoodPlease listar productos"})
