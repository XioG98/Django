import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_tareas.settings')
django.setup()

from django.contrib.auth.models import User
from tareas_app.models import Categoria, Tarea

def crear_datos_ejemplo():
    # Crear categorías de ejemplo
    categorias_ejemplo = [
        'Trabajo',
        'Personal',
        'Estudios',
        'Hogar',
        'Ejercicio',
        'Proyectos'
    ]
    
    print("Creando categorías...")
    for nombre in categorias_ejemplo:
        categoria, created = Categoria.objects.get_or_create(nombre=nombre)
        if created:
            print(f"✓ Categoría '{nombre}' creada")
        else:
            print(f"- Categoría '{nombre}' ya existe")
    
    # Obtener usuario admin
    try:
        usuario = User.objects.get(username='xiogr')
    except User.DoesNotExist:
        print("Usuario 'xiogr' no encontrado. Creando usuario de prueba...")
        usuario = User.objects.create_user(
            username='demo',
            password='demo123',
            email='demo@example.com'
        )
        print("✓ Usuario 'demo' creado")
    
    # Crear tareas de ejemplo
    tareas_ejemplo = [
        {
            'titulo': 'Completar presentación para reunión',
            'descripcion': 'Preparar slides para la reunión del lunes con el equipo de desarrollo',
            'categoria': 'Trabajo',
            'completada': False
        },
        {
            'titulo': 'Hacer ejercicio',
            'descripcion': 'Rutina de cardio y pesas en el gimnasio',
            'categoria': 'Ejercicio',
            'completada': True
        },
        {
            'titulo': 'Estudiar Django',
            'descripcion': 'Revisar documentación sobre vistas basadas en clases',
            'categoria': 'Estudios',
            'completada': False
        },
        {
            'titulo': 'Comprar víveres',
            'descripcion': 'Lista: leche, pan, frutas, verduras, carne',
            'categoria': 'Personal',
            'completada': False
        },
        {
            'titulo': 'Limpiar la casa',
            'descripcion': 'Limpieza general de todos los cuartos',
            'categoria': 'Hogar',
            'completada': True
        },
        {
            'titulo': 'Desarrollar API REST',
            'descripcion': 'Crear endpoints para el sistema de gestión de tareas',
            'categoria': 'Proyectos',
            'completada': False
        },
        {
            'titulo': 'Llamar al dentista',
            'descripcion': 'Agendar cita para limpieza dental',
            'categoria': 'Personal',
            'completada': False
        },
        {
            'titulo': 'Revisar emails',
            'descripcion': 'Responder emails pendientes del trabajo',
            'categoria': 'Trabajo',
            'completada': True
        }
    ]
    
    print("\nCreando tareas...")
    for tarea_data in tareas_ejemplo:
        categoria = Categoria.objects.get(nombre=tarea_data['categoria'])
        
        tarea, created = Tarea.objects.get_or_create(
            titulo=tarea_data['titulo'],
            usuario=usuario,
            defaults={
                'descripcion': tarea_data['descripcion'],
                'categoria': categoria,
                'completada': tarea_data['completada']
            }
        )
        
        if created:
            estado = "completada" if tarea.completada else "pendiente"
            print(f"✓ Tarea '{tarea.titulo}' creada ({estado})")
        else:
            print(f"- Tarea '{tarea.titulo}' ya existe")
    
    print("\n¡Datos de ejemplo creados exitosamente!")
    print(f"Total categorías: {Categoria.objects.count()}")
    print(f"Total tareas: {Tarea.objects.count()}")

if __name__ == '__main__':
    crear_datos_ejemplo()
