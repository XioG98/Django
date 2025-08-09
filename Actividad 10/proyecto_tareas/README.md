# Gestor de Tareas - Sistema de Autenticación

Un sistema de gestión de tareas completo desarrollado con Django, que incluye autenticación de usuarios y un CRUD completo para tareas y categorías.

## Características

### 🔐 Autenticación
- Sistema de login/logout
- Protección de vistas con decorador `@login_required`
- Redirección automática después del login/logout

### 📋 Gestión de Tareas
- **Crear**: Agregar nuevas tareas con título, descripción y categoría
- **Leer**: Ver lista completa de tareas y detalles individuales
- **Actualizar**: Editar tareas existentes y marcar como completadas
- **Eliminar**: Borrar tareas que ya no son necesarias

### 🏷️ Gestión de Categorías
- **Crear**: Agregar nuevas categorías para organizar tareas
- **Leer**: Ver lista de categorías con estadísticas
- **Actualizar**: Editar nombres de categorías
- **Eliminar**: Borrar categorías (elimina también sus tareas)

### 🎨 Interfaz Moderna
- Diseño responsivo con Bootstrap 5.3
- Iconos de Bootstrap Icons
- Dashboard informativo con estadísticas visuales (solo lectura)
- Navegación intuitiva separada para operaciones CRUD
- Mensajes de confirmación y error

### 🔍 Funcionalidades Avanzadas
- **Filtros**: Por categoría, estado (completada/pendiente), búsqueda por texto
- **Paginación**: Lista de tareas paginada para mejor rendimiento
- **Estadísticas**: Contadores en dashboard y vistas de categorías
- **Validaciones**: Prevención de duplicados y validación de formularios

## Instalación y Configuración

### Prerrequisitos
- Python 3.8+
- pip
- Git (opcional)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
```bash
# Si tienes Git
git clone <url-del-repositorio>
cd proyecto_tareas

# O simplemente descargar y extraer el ZIP
```

2. **Crear entorno virtual**
```bash
python -m venv env

# Activar entorno virtual
# En Windows:
env\Scripts\activate

# En Linux/Mac:
source env/bin/activate
```

3. **Instalar dependencias**
```bash
pip install django
```

4. **Ejecutar migraciones**
```bash
python manage.py migrate
```

5. **Crear superusuario**
```bash
python manage.py createsuperuser
```

6. **Cargar datos de ejemplo (opcional)**
```bash
python crear_datos_ejemplo.py
```

7. **Ejecutar servidor**
```bash
python manage.py runserver
```

8. **Acceder a la aplicación**
- Aplicación: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Estructura del Proyecto

```
proyecto_tareas/
├── manage.py
├── db.sqlite3
├── crear_datos_ejemplo.py
├── env/                    # Entorno virtual
├── proyecto_tareas/        # Configuración del proyecto
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── tareas_app/            # Aplicación principal
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py          # Modelos Tarea y Categoria
    ├── views.py           # Todas las vistas CRUD
    ├── urls.py            # URLs de la aplicación
    ├── migrations/        # Migraciones de la base de datos
    └── templates/         # Plantillas HTML
        ├── base.html      # Plantilla base con Bootstrap
        ├── login.html     # Página de login
        ├── dashboard.html # Dashboard principal
        ├── tareas/        # Plantillas para tareas
        │   ├── lista.html
        │   ├── formulario.html
        │   └── detalle.html
        └── categorias/    # Plantillas para categorías
            ├── lista.html
            ├── formulario.html
            └── detalle.html
```

## Modelos de Datos

### Categoria
- `nombre`: CharField(100) - Nombre de la categoría

### Tarea
- `titulo`: CharField(200) - Título de la tarea
- `descripcion`: TextField - Descripción detallada
- `completada`: BooleanField - Estado de la tarea
- `categoria`: ForeignKey(Categoria) - Categoría asignada
- `usuario`: ForeignKey(User) - Usuario propietario

## Vistas Implementadas

### Autenticación
- `login_view`: Inicio de sesión
- `logout_view`: Cierre de sesión

### Dashboard
- `dashboard`: Vista principal con estadísticas

### Tareas (CRUD)
- `lista_tareas`: Lista con filtros y paginación
- `crear_tarea`: Crear nueva tarea
- `ver_tarea`: Ver detalles de tarea
- `editar_tarea`: Editar tarea existente
- `completar_tarea`: Marcar tarea como completada
- `eliminar_tarea`: Eliminar tarea

### Categorías (CRUD)
- `lista_categorias`: Lista con estadísticas
- `crear_categoria`: Crear nueva categoría
- `ver_categoria`: Ver detalles y tareas de categoría
- `editar_categoria`: Editar categoría existente
- `eliminar_categoria`: Eliminar categoría

## URLs Disponibles

```
/                                    # Login
/logout/                            # Logout
/dashboard/                         # Dashboard principal

/tareas/                           # Lista de tareas
/tareas/crear/                     # Crear tarea
/tareas/<id>/                      # Ver tarea
/tareas/<id>/editar/               # Editar tarea
/tareas/<id>/completar/            # Completar tarea
/tareas/<id>/eliminar/             # Eliminar tarea

/categorias/                       # Lista de categorías
/categorias/crear/                 # Crear categoría
/categorias/<id>/                  # Ver categoría
/categorias/<id>/editar/           # Editar categoría
/categorias/<id>/eliminar/         # Eliminar categoría
```

## Funcionalidades de Seguridad

- Todas las vistas están protegidas con `@login_required`
- Las tareas solo son visibles para el usuario que las creó
- Validación CSRF en todos los formularios
- Prevención de eliminación accidental con confirmaciones JavaScript

## Tecnologías Utilizadas

- **Backend**: Django 5.2.4
- **Frontend**: Bootstrap 5.3.0, Bootstrap Icons
- **Base de datos**: SQLite (por defecto)
- **Lenguaje**: Python 3.13

## Datos de Prueba

El script `crear_datos_ejemplo.py` crea:
- 6 categorías predefinidas
- 8 tareas de ejemplo con diferentes estados
- Usuario de prueba (si no existe el usuario principal)

## Personalización

Para personalizar la aplicación:

1. **Estilos**: Modificar las clases de Bootstrap en las plantillas
2. **Modelos**: Agregar campos en `models.py` y crear migraciones
3. **Funcionalidades**: Agregar nuevas vistas en `views.py` y URLs en `urls.py`
4. **Validaciones**: Implementar validaciones personalizadas en los modelos

## Próximas Mejoras

- [ ] Sistema de fechas de vencimiento
- [ ] Notificaciones por email
- [ ] Búsqueda avanzada
- [ ] Exportación a PDF/Excel
- [ ] API REST para móviles
- [ ] Sistema de etiquetas
- [ ] Colaboración entre usuarios

## Contribución

Para contribuir al proyecto:
1. Fork del repositorio
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

**Desarrollado como parte de la Actividad de Aprendizaje #10 - Autenticación**
*SENA - Análisis y Desarrollo de Software*
