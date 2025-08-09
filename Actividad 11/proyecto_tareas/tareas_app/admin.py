from django.contrib import admin
from .models import Categoria, Tarea

# Inline para mostrar tareas dentro de categorías
class TareaInline(admin.TabularInline):
    model = Tarea
    extra = 0
    fields = ('titulo', 'usuario', 'completada')
    readonly_fields = ('usuario',)
    can_delete = False

# Configuración del admin para Categorías
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cantidad_tareas', 'tareas_completadas', 'tareas_pendientes', 'fecha_creacion_formateada')
    search_fields = ('nombre',)
    list_filter = ('fecha_creacion',)
    ordering = ('nombre',)
    inlines = [TareaInline]
    
    def cantidad_tareas(self, obj):
        return obj.tarea_set.count()
    cantidad_tareas.short_description = 'Total Tareas'
    
    def tareas_completadas(self, obj):
        return obj.tarea_set.filter(completada=True).count()
    tareas_completadas.short_description = 'Completadas'
    
    def tareas_pendientes(self, obj):
        return obj.tarea_set.filter(completada=False).count()
    tareas_pendientes.short_description = 'Pendientes'
    
    def fecha_creacion_formateada(self, obj):
        if obj.fecha_creacion:
            return obj.fecha_creacion.strftime('%d/%m/%Y')
        return "N/A"
    fecha_creacion_formateada.short_description = 'Fecha de Creación'
    fecha_creacion_formateada.admin_order_field = 'fecha_creacion'

# Configuración del admin para Tareas
@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'usuario', 'completada', 'fecha_creacion_formateada')
    list_filter = ('completada', 'categoria', 'usuario', 'fecha_creacion')
    search_fields = ('titulo', 'descripcion')
    list_editable = ('completada',)
    ordering = ('-fecha_creacion',)
    date_hierarchy = 'fecha_creacion'
    actions = ['marcar_completadas', 'marcar_pendientes']
    
    fieldsets = (
        ('Información General', {
            'fields': ('titulo', 'descripcion')
        }),
        ('Clasificación', {
            'fields': ('categoria', 'usuario')
        }),
        ('Estado', {
            'fields': ('completada',)
        }),
    )
    
    def fecha_creacion_formateada(self, obj):
        if obj.fecha_creacion:
            return obj.fecha_creacion.strftime('%d/%m/%Y %H:%M')
        return "N/A"
    fecha_creacion_formateada.short_description = 'Fecha de Creación'
    fecha_creacion_formateada.admin_order_field = 'fecha_creacion'
    
    # Acciones personalizadas
    def marcar_completadas(self, request, queryset):
        count = queryset.update(completada=True)
        self.message_user(request, f'{count} tareas marcadas como completadas.')
    marcar_completadas.short_description = "Marcar seleccionadas como completadas"
    
    def marcar_pendientes(self, request, queryset):
        count = queryset.update(completada=False)
        self.message_user(request, f'{count} tareas marcadas como pendientes.')
    marcar_pendientes.short_description = "Marcar seleccionadas como pendientes"
    
    # Filtrar tareas por usuario en el admin (solo para usuarios no administradores)
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(usuario=request.user)
    
    # Establecer automáticamente el usuario actual al crear una tarea
    def save_model(self, request, obj, form, change):
        if not change and not obj.usuario_id:  # Si es una nueva tarea y no tiene usuario
            obj.usuario = request.user
        super().save_model(request, obj, form, change)

# Personalización del sitio admin
admin.site.site_header = "Gestor de Tareas - Administración"
admin.site.site_title = "Gestor de Tareas"
admin.site.index_title = "Panel de Administración"
