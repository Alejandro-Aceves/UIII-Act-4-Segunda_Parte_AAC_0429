from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_instrumental, name='inicio_instrumental'),

    # Instrumentos
    path('instrumentos/agregar/', views.agregar_instrumento, name='agregar_instrumento'),
    path('instrumentos/ver/', views.ver_instrumento, name='ver_instrumento'),
    path('instrumentos/actualizar/<int:id>/', views.actualizar_instrumento, name='actualizar_instrumento'),
    path('instrumentos/realizar_actualizacion/<int:id>/', views.realizar_actualizacion_instrumento, name='realizar_actualizacion_instrumento'),
    path('instrumentos/borrar/<int:id>/', views.borrar_instrumento, name='borrar_instrumento'),

    # Ventas
    path('ventas/agregar/', views.agregar_venta, name='agregar_venta'),
    path('ventas/ver/', views.ver_venta, name='ver_venta'),
    path('ventas/actualizar/<int:id>/', views.actualizar_venta, name='actualizar_venta'),
    path('ventas/realizar_actualizacion/<int:id>/', views.realizar_actualizacion_venta, name='realizar_actualizacion_venta'),
    path('ventas/borrar/<int:id>/', views.borrar_venta, name='borrar_venta'),
]