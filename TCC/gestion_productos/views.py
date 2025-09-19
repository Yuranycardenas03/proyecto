from django.shortcuts import render, redirect
from .forms import UsuarioForm, ProductoForm, PedidoForm, MetodoPagoForm
from .models import Usuario, Producto, Pedido, MetodoPago

# ---------- Formularios ----------
def registrar_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('exito')
    else:
        form = UsuarioForm()
    return render(request, 'gestion_productos/formulario.html', {'form': form, 'titulo': 'Registrar Usuario'})


def registrar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('exito')
    else:
        form = ProductoForm()
    return render(request, 'gestion_productos/formulario.html', {'form': form, 'titulo': 'Registrar Producto'})


def registrar_pedido(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('exito')
    else:
        form = PedidoForm()
    return render(request, 'gestion_productos/formulario.html', {'form': form, 'titulo': 'Registrar Pedido'})


def registrar_metodo_pago(request):
    if request.method == 'POST':
        form = MetodoPagoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('exito')
    else:
        form = MetodoPagoForm()
    return render(request, 'gestion_productos/formulario.html', {'form': form, 'titulo': 'Registrar Método de Pago'})


def exito(request):
    return render(request, 'gestion_productos/exito.html')


# ---------- Listados ----------
def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'gestion_productos/lista_usuarios.html', {'usuarios': usuarios})


def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'gestion_productos/lista_productos.html', {'productos': productos})


def lista_pedidos(request):
    pedidos = Pedido.objects.all()
    return render(request, 'gestion_productos/lista_pedidos.html', {'pedidos': pedidos})


def lista_metodos_pago(request):
    metodos = MetodoPago.objects.all()
    return render(request, 'gestion_productos/lista_metodos_pago.html', {'metodos': metodos})

def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'gestion_productos/lista_usuarios.html', {'usuarios': usuarios})



def dashboard(request):
    return render(request, "gestion_productos/dashboard.html")

