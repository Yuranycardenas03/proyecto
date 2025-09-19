from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.dashboard, name='dashboard'),
    path('registrar-usuario/', views.registrar_usuario, name='registrar_usuario'),
    path('registrar-producto/', views.registrar_producto, name='registrar_producto'),
    path('registrar-pedido/', views.registrar_pedido, name='registrar_pedido'),
    path('registrar-metodo-pago/', views.registrar_metodo_pago, name='registrar_metodo_pago'),
    

    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('productos/', views.lista_productos, name='lista_productos'),
    path('pedidos/', views.lista_pedidos, name='lista_pedidos'),
    path('metodos-pago/', views.lista_metodos_pago, name='lista_metodos_pago'),
    

    path('exito/', views.exito, name='exito'),
]
