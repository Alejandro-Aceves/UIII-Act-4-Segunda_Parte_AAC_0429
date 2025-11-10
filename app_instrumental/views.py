from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Instrumento, Venta

# ---------- Inicio ----------
def inicio_instrumental(request):
    # pasar 'now' para footer
    return render(request, 'inicio.html', {'now': timezone.now()})

# ---------- CRUD Instrumentos ----------
def agregar_instrumento(request):
    if request.method == 'POST':
        Instrumento.objects.create(
            nombre=request.POST.get('nombre'),
            marca=request.POST.get('marca'),
            modelo=request.POST.get('modelo'),
            precio_venta=request.POST.get('precio_venta') or 0,
            cantidad_stock=request.POST.get('cantidad_stock') or 0,
            categoria=request.POST.get('categoria'),
            fecha_ingreso=request.POST.get('fecha_ingreso') or timezone.now().date()
        )
        return redirect('ver_instrumento')
    return render(request, 'instrumentos/agregar_instrumento.html')

def ver_instrumento(request):
    instrumentos = Instrumento.objects.all()
    return render(request, 'instrumentos/ver_instrumento.html', {'instrumentos': instrumentos})

def actualizar_instrumento(request, id):
    instrumento = get_object_or_404(Instrumento, id_instrumento=id)
    return render(request, 'instrumentos/actualizar_instrumento.html', {'instrumento': instrumento})

def realizar_actualizacion_instrumento(request, id):
    instrumento = get_object_or_404(Instrumento, id_instrumento=id)
    if request.method == 'POST':
        instrumento.nombre = request.POST.get('nombre')
        instrumento.marca = request.POST.get('marca')
        instrumento.modelo = request.POST.get('modelo')
        instrumento.precio_venta = request.POST.get('precio_venta') or instrumento.precio_venta
        instrumento.cantidad_stock = request.POST.get('cantidad_stock') or instrumento.cantidad_stock
        instrumento.categoria = request.POST.get('categoria')
        instrumento.fecha_ingreso = request.POST.get('fecha_ingreso') or instrumento.fecha_ingreso
        instrumento.save()
        return redirect('ver_instrumento')
    return redirect('actualizar_instrumento', id=id)

def borrar_instrumento(request, id):
    instrumento = get_object_or_404(Instrumento, id_instrumento=id)
    if request.method == 'POST':
        instrumento.delete()
        return redirect('ver_instrumento')
    return render(request, 'instrumentos/borrar_instrumento.html', {'instrumento': instrumento})

# ---------- CRUD Ventas ----------
def agregar_venta(request):
    if request.method == 'POST':
        Venta.objects.create(
            fecha_venta=request.POST.get('fecha_venta') or timezone.now().date(),
            total_venta=request.POST.get('total_venta') or 0,
            iva_aplicado=request.POST.get('iva_aplicado') or 0,
            numero_transaccion=request.POST.get('numero_transaccion'),
            nombre_vendedor=request.POST.get('nombre_vendedor'),
            registro_caja=request.POST.get('registro_caja')
        )
        return redirect('ver_venta')
    return render(request, 'ventas/agregar_venta.html')

def ver_venta(request):
    ventas = Venta.objects.all()
    return render(request, 'ventas/ver_venta.html', {'ventas': ventas})

def actualizar_venta(request, id):
    venta = get_object_or_404(Venta, id_venta=id)
    return render(request, 'ventas/actualizar_venta.html', {'venta': venta})

def realizar_actualizacion_venta(request, id):
    venta = get_object_or_404(Venta, id_venta=id)
    if request.method == 'POST':
        venta.fecha_venta = request.POST.get('fecha_venta') or venta.fecha_venta
        venta.total_venta = request.POST.get('total_venta') or venta.total_venta
        venta.iva_aplicado = request.POST.get('iva_aplicado') or venta.iva_aplicado
        venta.numero_transaccion = request.POST.get('numero_transaccion')
        venta.nombre_vendedor = request.POST.get('nombre_vendedor')
        venta.registro_caja = request.POST.get('registro_caja')
        venta.save()
        return redirect('ver_venta')
    return redirect('actualizar_venta', id=id)

def borrar_venta(request, id):
    venta = get_object_or_404(Venta, id_venta=id)
    if request.method == 'POST':
        venta.delete()
        return redirect('ver_venta')
    return render(request, 'ventas/borrar_venta.html', {'venta': venta})