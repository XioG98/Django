from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required 
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.cache import never_cache
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.core.cache import cache
from django.http import HttpResponse
import re
from datetime import timedelta
from .models import Tarea, Categoria

# Security helper functions
def get_client_ip(request):
    """Get client IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def is_rate_limited(request, action, limit=5, window=300):
    """Check if user is rate limited for specific action"""
    ip = get_client_ip(request)
    cache_key = f"rate_limit_{action}_{ip}"
    attempts = cache.get(cache_key, 0)
    
    if attempts >= limit:
        return True
    
    cache.set(cache_key, attempts + 1, window)
    return False

def validate_password_strength(password):
    """Validate password strength"""
    if len(password) < 8:
        raise ValidationError("La contraseña debe tener al menos 8 caracteres.")
    
    if not re.search(r'[A-Z]', password):
        raise ValidationError("La contraseña debe contener al menos una letra mayúscula.")
    
    if not re.search(r'[a-z]', password):
        raise ValidationError("La contraseña debe contener al menos una letra minúscula.")
    
    if not re.search(r'\d', password):
        raise ValidationError("La contraseña debe contener al menos un número.")
    
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        raise ValidationError("La contraseña debe contener al menos un carácter especial.")

# VISTA LOGIN
@csrf_protect
@never_cache
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        # Rate limiting for login attempts
        if is_rate_limited(request, 'login', limit=5, window=900):  # 5 attempts per 15 minutes
            messages.error(request, 'Demasiados intentos de inicio de sesión. Intente nuevamente en 15 minutos.')
            return HttpResponse("Too many login attempts. Please try again later.", status=429)
        
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        
        # Input validation
        if not username or not password:
            messages.error(request, 'Usuario y contraseña son requeridos.')
            return render(request, 'login.html')
        
        # Sanitize username (alphanumeric and common chars only)
        if not re.match(r'^[a-zA-Z0-9@._-]+$', username):
            messages.error(request, 'Usuario contiene caracteres no válidos.')
            return render(request, 'login.html')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.is_active:
                login(request, user)
                # Clear rate limiting on successful login
                cache_key = f"rate_limit_login_{get_client_ip(request)}"
                cache.delete(cache_key)
                
                # Log successful login
                messages.success(request, f'Bienvenido, {user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Cuenta desactivada. Contacte al administrador.')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'login.html')

# VISTA REGISTRO
@csrf_protect
@never_cache
def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        # Rate limiting for registration attempts
        if is_rate_limited(request, 'register', limit=3, window=3600):  # 3 attempts per hour
            messages.error(request, 'Demasiados intentos de registro. Intente nuevamente en 1 hora.')
            return HttpResponse("Too many registration attempts. Please try again later.", status=429)
        
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        
        # Input validation
        errors = []
        
        if not username:
            errors.append('El nombre de usuario es requerido.')
        elif len(username) < 3:
            errors.append('El nombre de usuario debe tener al menos 3 caracteres.')
        elif not re.match(r'^[a-zA-Z0-9@._-]+$', username):
            errors.append('El nombre de usuario solo puede contener letras, números y los caracteres @._-')
        elif User.objects.filter(username=username).exists():
            errors.append('Este nombre de usuario ya está en uso.')
        
        if not email:
            errors.append('El email es requerido.')
        elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            errors.append('Ingrese un email válido.')
        elif User.objects.filter(email=email).exists():
            errors.append('Este email ya está registrado.')
        
        if not password1:
            errors.append('La contraseña es requerida.')
        elif password1 != password2:
            errors.append('Las contraseñas no coinciden.')
        else:
            try:
                validate_password_strength(password1)
                validate_password(password1)
            except ValidationError as e:
                errors.extend(e.messages)
        
        if first_name and not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$', first_name):
            errors.append('El nombre solo puede contener letras.')
        
        if last_name and not re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$', last_name):
            errors.append('El apellido solo puede contener letras.')
        
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'register.html')
        
        try:
            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )
            
            messages.success(request, 'Usuario registrado exitosamente. Ya puedes iniciar sesión.')
            return redirect('login')
            
        except Exception as e:
            messages.error(request, 'Error al crear el usuario. Intente nuevamente.')
            return render(request, 'register.html')
    
    return render(request, 'register.html')
        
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