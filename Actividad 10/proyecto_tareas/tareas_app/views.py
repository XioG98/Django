from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required 
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from .models import Tarea, Categoria

# VISTA LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username = username, password = password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request,'login.html', {'error': 'Usuario o contraseña incorrectos'})
    return render(request, 'login.html')
        
 # Vista de logout
def logout_view(request):
    logout(request)
    return redirect('login')

# Vista protegida: dashboard
@login_required
def dashboard(request):
    tareas = Tarea.objects.filter(usuario=request.user).order_by('-id')[:5]
    total_tareas = Tarea.objects.filter(usuario=request.user).count()
    tareas_completadas = Tarea.objects.filter(usuario=request.user, completada=True).count()
    tareas_pendientes = total_tareas - tareas_completadas
    total_categorias = Categoria.objects.count()
    
    # Resumen de categorías con cantidad de tareas del usuario
    categorias_resumen = []
    for categoria in Categoria.objects.all()[:5]:  # Mostrar solo las primeras 5
        cantidad_tareas_usuario = Tarea.objects.filter(usuario=request.user, categoria=categoria).count()
        if cantidad_tareas_usuario > 0:  # Solo mostrar categorías que tienen tareas del usuario
            categorias_resumen.append({
                'nombre': categoria.nombre,
                'cantidad_tareas': cantidad_tareas_usuario
            })
    
    context = {
        'tareas': tareas,
        'total_tareas': total_tareas,
        'tareas_completadas': tareas_completadas,
        'tareas_pendientes': tareas_pendientes,
        'total_categorias': total_categorias,
        'categorias_resumen': categorias_resumen,
    }
    return render(request, 'dashboard.html', context)

# ============ VISTAS PARA TAREAS ============

@login_required
def lista_tareas(request):
    tareas = Tarea.objects.filter(usuario=request.user)
    categorias = Categoria.objects.all()
    
    # Filtros
    categoria_id = request.GET.get('categoria')
    estado = request.GET.get('estado')
    buscar = request.GET.get('buscar')
    
    if categoria_id:
        tareas = tareas.filter(categoria_id=categoria_id)
    
    if estado == 'completada':
        tareas = tareas.filter(completada=True)
    elif estado == 'pendiente':
        tareas = tareas.filter(completada=False)
    
    if buscar:
        tareas = tareas.filter(
            Q(titulo__icontains=buscar) | Q(descripcion__icontains=buscar)
        )
    
    tareas = tareas.order_by('-id')
    
    # Paginación
    paginator = Paginator(tareas, 9)  # 9 tareas por página
    page_number = request.GET.get('page')
    tareas = paginator.get_page(page_number)
    
    context = {
        'tareas': tareas,
        'categorias': categorias,
    }
    return render(request, 'tareas/lista.html', context)

@login_required
def crear_tarea(request):
    categorias = Categoria.objects.all()
    
    if request.method == 'POST':
        titulo = request.POST['titulo']
        descripcion = request.POST.get('descripcion', '')
        categoria_id = request.POST['categoria']
        
        categoria = get_object_or_404(Categoria, id=categoria_id)
        
        Tarea.objects.create(
            titulo=titulo,
            descripcion=descripcion,
            categoria=categoria,
            usuario=request.user
        )
        
        messages.success(request, 'Tarea creada exitosamente.')
        return redirect('lista_tareas')
    
    return render(request, 'tareas/formulario.html', {'categorias': categorias})

@login_required
def ver_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    return render(request, 'tareas/detalle.html', {'tarea': tarea})

@login_required
def editar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    categorias = Categoria.objects.all()
    
    if request.method == 'POST':
        tarea.titulo = request.POST['titulo']
        tarea.descripcion = request.POST.get('descripcion', '')
        categoria_id = request.POST['categoria']
        tarea.categoria = get_object_or_404(Categoria, id=categoria_id)
        tarea.completada = 'completada' in request.POST
        tarea.save()
        
        messages.success(request, 'Tarea actualizada exitosamente.')
        return redirect('ver_tarea', tarea_id=tarea.id)
    
    return render(request, 'tareas/formulario.html', {
        'tarea': tarea,
        'categorias': categorias
    })

@login_required
def completar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    tarea.completada = True
    tarea.save()
    messages.success(request, f'Tarea "{tarea.titulo}" marcada como completada.')
    return redirect('lista_tareas')

@login_required
def eliminar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, id=tarea_id, usuario=request.user)
    titulo = tarea.titulo
    tarea.delete()
    messages.success(request, f'Tarea "{titulo}" eliminada exitosamente.')
    return redirect('lista_tareas')

# ============ VISTAS PARA CATEGORÍAS ============

@login_required
def lista_categorias(request):
    categorias = Categoria.objects.annotate(
        tareas_count=Count('tarea'),
        tareas_completadas=Count('tarea', filter=Q(tarea__completada=True)),
        tareas_pendientes=Count('tarea', filter=Q(tarea__completada=False))
    )
    return render(request, 'categorias/lista.html', {'categorias': categorias})

@login_required
def crear_categoria(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        
        if Categoria.objects.filter(nombre=nombre).exists():
            messages.error(request, 'Ya existe una categoría con ese nombre.')
            return render(request, 'categorias/formulario.html')
        
        Categoria.objects.create(nombre=nombre)
        messages.success(request, 'Categoría creada exitosamente.')
        return redirect('lista_categorias')
    
    return render(request, 'categorias/formulario.html')

@login_required
def ver_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    tareas = Tarea.objects.filter(categoria=categoria)
    total_tareas = tareas.count()
    tareas_completadas = tareas.filter(completada=True).count()
    tareas_pendientes = total_tareas - tareas_completadas
    porcentaje_completado = round((tareas_completadas / total_tareas * 100) if total_tareas > 0 else 0)
    
    context = {
        'categoria': categoria,
        'tareas': tareas,
        'total_tareas': total_tareas,
        'tareas_completadas': tareas_completadas,
        'tareas_pendientes': tareas_pendientes,
        'porcentaje_completado': porcentaje_completado,
    }
    return render(request, 'categorias/detalle.html', context)

@login_required
def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    
    if request.method == 'POST':
        nombre = request.POST['nombre']
        
        if Categoria.objects.filter(nombre=nombre).exclude(id=categoria.id).exists():
            messages.error(request, 'Ya existe una categoría con ese nombre.')
            return render(request, 'categorias/formulario.html', {'categoria': categoria})
        
        categoria.nombre = nombre
        categoria.save()
        messages.success(request, 'Categoría actualizada exitosamente.')
        return redirect('ver_categoria', categoria_id=categoria.id)
    
    return render(request, 'categorias/formulario.html', {'categoria': categoria})

@login_required
def eliminar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    nombre = categoria.nombre
    categoria.delete()
    messages.success(request, f'Categoría "{nombre}" eliminada exitosamente.')
    return redirect('lista_categorias')