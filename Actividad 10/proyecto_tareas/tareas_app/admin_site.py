from django.contrib.admin import AdminSite
from django.shortcuts import render
from django.contrib.auth.decorators import staff_member_required
from django.utils.decorators import method_decorator
from .models import Tarea, Categoria
from django.contrib.auth.models import User
from django.db.models import Count, Q

class GestorTareasAdminSite(AdminSite):
    site_header = "Gestor de Tareas - Administración"
    site_title = "Gestor de Tareas Admin"
    index_title = "Panel de Control Administrativo"
    
    def index(self, request, extra_context=None):
        extra_context = extra_context or {}
        
        # Estadísticas generales
        total_usuarios = User.objects.count()
        total_categorias = Categoria.objects.count()
        total_tareas = Tarea.objects.count()
        tareas_completadas = Tarea.objects.filter(completada=True).count()
        tareas_pendientes = total_tareas - tareas_completadas
        
        # Estadísticas por categoría
        categorias_stats = Categoria.objects.annotate(
            total_tareas=Count('tarea'),
            tareas_completadas=Count('tarea', filter=Q(tarea__completada=True)),
            tareas_pendientes=Count('tarea', filter=Q(tarea__completada=False))
        ).order_by('-total_tareas')[:5]
        
        # Usuarios más activos
        usuarios_activos = User.objects.annotate(
            total_tareas=Count('tarea'),
            tareas_completadas=Count('tarea', filter=Q(tarea__completada=True))
        ).filter(total_tareas__gt=0).order_by('-total_tareas')[:5]
        
        extra_context.update({
            'total_usuarios': total_usuarios,
            'total_categorias': total_categorias,
            'total_tareas': total_tareas,
            'tareas_completadas': tareas_completadas,
            'tareas_pendientes': tareas_pendientes,
            'categorias_stats': categorias_stats,
            'usuarios_activos': usuarios_activos,
            'porcentaje_completado': round((tareas_completadas / total_tareas * 100) if total_tareas > 0 else 0),
        })
        
        return super().index(request, extra_context)

# Instancia personalizada del admin
admin_site = GestorTareasAdminSite(name='gestor_admin')
