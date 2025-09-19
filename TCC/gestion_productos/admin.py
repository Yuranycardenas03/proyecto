from django.contrib import admin
from .models import Administrador, Usuario, Producto, Carrito, Pedido, MetodoPago, Factura

admin.site.register(Administrador)
admin.site.register(Usuario)
admin.site.register(Producto)
admin.site.register(Carrito)
admin.site.register(Pedido)
admin.site.register(MetodoPago)
admin.site.register(Factura)
