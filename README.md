# 📋 Sistema de Gestión de Tareas (TODO List)

Sistema completo de gestión de tareas desarrollado con **Test-Driven Development (TDD)** aplicando principios **SOLID** y **Clean Code**.

## 🎯 Características

- ✅ Creación, actualización y eliminación de tareas
- ✅ Sistema de prioridades (LOW, MEDIUM, HIGH, URGENT)
- ✅ Estados de tareas (PENDING, IN_PROGRESS, COMPLETED, CANCELLED)
- ✅ Búsqueda y filtrado avanzado
- ✅ Ordenamiento por prioridad
- ✅ Cobertura de tests > 80%
- ✅ Validaciones robustas

## 🏗️ Arquitectura

### Principios SOLID Aplicados

- **SRP (Single Responsibility)**: Cada clase tiene una única responsabilidad
  - `Task`: Representa una tarea individual
  - `TaskManager`: Gestiona la colección de tareas
  
- **OCP (Open/Closed)**: Abierto a extensión, cerrado a modificación
  - Sistema de Enums para estados y prioridades extensible
  
- **DIP (Dependency Inversion)**: Dependencia de abstracciones
  - Uso de Enums como contratos

### Estructura del Proyecto

```
todo-list-testing/
├── src/
│   ├── __init__.py          # Exportaciones del módulo
│   ├── task.py              # Clase Task y Enums
│   └── task_manager.py      # Clase TaskManager
├── tests/
│   ├── test_task.py         # Tests unitarios Task
│   └── test_manager.py      # Tests TaskManager
├── .gitignore               # Archivos ignorados
├── requirements.txt         # Dependencias
└── README.md               # Este archivo
```

## 🚀 Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

```bash
# 1. Clonar el repositorio
git clone <repository-url>
cd todo-list-testing

# 2. Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

## 🧪 Testing

### Ejecutar Tests

```bash
# Ejecutar todos los tests
pytest

# Ejecutar con verbose
pytest -v

# Ejecutar tests específicos
pytest tests/test_task.py
pytest tests/test_manager.py
```

### Cobertura de Código

```bash
# Generar reporte de cobertura
pytest --cov=src --cov-report=html

# Ver reporte en terminal
pytest --cov=src --cov-report=term-missing

# Abrir reporte HTML
open htmlcov/index.html  # En macOS/Linux
start htmlcov/index.html # En Windows
```

### Estructura de Tests

**Tests Unitarios (`test_task.py`)**
- TestTaskCreation: Creación de tareas
- TestTaskUpdate: Actualización de campos
- TestTaskQueries: Consultas de estado
- TestTaskSerialization: Serialización
- TestPriorityEnum: Validación de prioridades
- TestStatusEnum: Validación de estados

**Tests de Integración (`test_manager.py`)**
- TestTaskManagerCreation: Inicialización
- TestTaskManagerAddTask: Agregar tareas
- TestTaskManagerGetTask: Obtener tareas
- TestTaskManagerUpdateTask: Actualizar tareas
- TestTaskManagerDeleteTask: Eliminar tareas
- TestTaskManagerFilterByStatus: Filtros por estado
- TestTaskManagerFilterByPriority: Filtros por prioridad
- TestTaskManagerActiveAndCompleted: Tareas activas/completadas
- TestTaskManagerSearch: Búsqueda de tareas
- TestTaskManagerCounting: Conteo de tareas
- TestTaskManagerSorting: Ordenamiento
- TestTaskManagerQuickActions: Acciones rápidas
- TestTaskManagerIntegration: Flujos completos

## 📖 Uso

### Ejemplo Básico

```python
from src import TaskManager, Priority, Status

# Crear gestor
manager = TaskManager()

# Agregar tareas
task1 = manager.add_task("Comprar víveres", priority=Priority.HIGH)
task2 = manager.add_task("Estudiar Python", priority=Priority.MEDIUM)
task3 = manager.add_task("Hacer ejercicio", priority=Priority.LOW)

# Actualizar tarea
manager.update_task(task1.id, status=Status.IN_PROGRESS)

# Marcar como completada
manager.mark_as_completed(task1.id)

# Obtener tareas activas
active_tasks = manager.get_active_tasks()
print(f"Tareas activas: {len(active_tasks)}")

# Buscar tareas
results = manager.search_by_title("Python")

# Filtrar por prioridad
high_priority = manager.get_by_priority(Priority.HIGH)

# Ordenar por prioridad
sorted_tasks = manager.get_tasks_sorted_by_priority()
```

### Ejemplo Avanzado

```python
from src import TaskManager, Priority, Status

# Crear gestor
manager = TaskManager()

# Agregar múltiples tareas
tasks_data = [
    ("Revisar emails", Priority.MEDIUM, "Revisar bandeja de entrada"),
    ("Reunión equipo", Priority.HIGH, "Reunión semanal a las 10am"),
    ("Actualizar documentación", Priority.LOW, "Docs del proyecto"),
    ("Bug crítico", Priority.URGENT, "Resolver error en producción")
]

for title, priority, desc in tasks_data:
    manager.add_task(title, priority=priority, description=desc)

# Workflow completo
print(f"Total de tareas: {manager.count_tasks()}")

# Priorizar tareas urgentes
urgent_tasks = manager.get_by_priority(Priority.URGENT)
for task in urgent_tasks:
    manager.mark_as_in_progress(task.id)

# Completar tareas
pending_tasks = manager.get_by_status(Status.PENDING)
if pending_tasks:
    manager.mark_as_completed(pending_tasks[0].id)

# Reporte de estado
print(f"Pendientes: {manager.count_by_status(Status.PENDING)}")
print(f"En progreso: {manager.count_by_status(Status.IN_PROGRESS)}")
print(f"Completadas: {manager.count_by_status(Status.COMPLETED)}")

# Buscar y actualizar
search_results = manager.search_by_title("documentación")
for task in search_results:
    manager.update_task(task.id, priority=Priority.MEDIUM)
```

## 🔧 API Reference

### Clase Task

#### Atributos
- `id`: int - Identificador único
- `title`: str - Título de la tarea
- `priority`: Priority - Nivel de prioridad
- `status`: Status - Estado actual
- `description`: str (opcional) - Descripción detallada
- `created_at`: datetime - Fecha de creación
- `updated_at`: datetime - Última actualización

#### Métodos
- `update_status(new_status: Status)` - Actualiza el estado
- `update_priority(new_priority: Priority)` - Actualiza la prioridad
- `update_title(new_title: str)` - Actualiza el título
- `is_completed() -> bool` - Verifica si está completada
- `is_active() -> bool` - Verifica si está activa
- `to_dict() -> dict` - Convierte a diccionario

### Clase TaskManager

#### Métodos de Gestión
- `add_task(title, priority, description) -> Task` - Agrega tarea
- `get_task(task_id) -> Optional[Task]` - Obtiene tarea por ID
- `update_task(task_id, **kwargs) -> Optional[Task]` - Actualiza tarea
- `delete_task(task_id) -> bool` - Elimina tarea
- `get_all_tasks() -> List[Task]` - Obtiene todas las tareas
- `clear_all_tasks()` - Elimina todas las tareas

#### Métodos de Filtrado
- `get_by_status(status) -> List[Task]` - Filtra por estado
- `get_by_priority(priority) -> List[Task]` - Filtra por prioridad
- `get_active_tasks() -> List[Task]` - Obtiene tareas activas
- `get_completed_tasks() -> List[Task]` - Obtiene completadas
- `search_by_title(term) -> List[Task]` - Busca por título

#### Métodos de Ordenamiento
- `get_tasks_sorted_by_priority(descending) -> List[Task]` - Ordena por prioridad

#### Métodos de Conteo
- `count_tasks() -> int` - Cuenta todas las tareas
- `count_by_status(status) -> int` - Cuenta por estado

#### Acciones Rápidas
- `mark_as_completed(task_id) -> Optional[Task]` - Marca como completada
- `mark_as_in_progress(task_id) -> Optional[Task]` - Marca en progreso

### Enums

#### Priority
- `LOW` = 1
- `MEDIUM` = 2
- `HIGH` = 3
- `URGENT` = 4

#### Status
- `PENDING` = "pending"
- `IN_PROGRESS` = "in_progress"
- `COMPLETED` = "completed"
- `CANCELLED` = "cancelled"

## 🧹 Clean Code Principles

### Aplicados en el Proyecto

1. **Nombres Descriptivos**: Variables y funciones con nombres claros
2. **Funciones Pequeñas**: Cada función hace una cosa
3. **DRY (Don't Repeat Yourself)**: Sin código duplicado
4. **Comentarios Útiles**: Docstrings en todas las clases y métodos
5. **Manejo de Errores**: Validaciones y excepciones apropiadas
6. **Testing**: Cobertura exhaustiva con TDD

### Convenciones de Código

- PEP 8 para estilo de código Python
- Docstrings estilo Google
- Type hints en firmas de métodos
- Nombres en inglés para código, español para comentarios

## 🔄 Flujo TDD Aplicado

### Ciclo Red-Green-Refactor

1. **Red**: Escribir test que falle
2. **Green**: Código mínimo para pasar el test
3. **Refactor**: Mejorar sin romper tests
4. **Commit**: Guardar progreso

### Ejemplo del Proceso

```bash
# 1. Escribir test
# tests/test_task.py - test_create_task_with_minimum_params()

# 2. Ejecutar y ver fallar
pytest tests/test_task.py::TestTaskCreation::test_create_task_with_minimum_params

# 3. Implementar código mínimo
# src/task.py - Clase Task

# 4. Ejecutar y ver pasar
pytest tests/test_task.py::TestTaskCreation::test_create_task_with_minimum_params

# 5. Refactorizar
# Mejorar implementación

# 6. Commit
git add .
git commit -m "feat: Add Task creation with minimum params"
```

## 📊 Métricas de Calidad

### Cobertura de Tests
- **Objetivo**: > 80%
- **Actual**: ~95%
- **Líneas cubiertas**: 250+
- **Tests ejecutados**: 70+

### Complejidad Ciclomática
- Promedio: < 5 por función
- Máxima: < 10

### Mantenibilidad
- Funciones: < 20 líneas promedio
- Clases: < 200 líneas promedio

## 🤝 Contribuir

### Guidelines

1. Fork el repositorio
2. Crear branch para feature (`git checkout -b feature/AmazingFeature`)
3. Escribir tests primero (TDD)
4. Implementar feature
5. Asegurar cobertura > 80%
6. Commit (`git commit -m 'feat: Add AmazingFeature'`)
7. Push (`git push origin feature/AmazingFeature`)
8. Abrir Pull Request

### Formato de Commits

```
feat: Nueva característica
fix: Corrección de bug
test: Agregar tests
docs: Documentación
refactor: Refactorización
style: Formato de código
```

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👥 Autores

- Desarrollado como proyecto educativo
- Aplicación práctica de TDD y SOLID

## 🙏 Agradecimientos

- Principios SOLID de Robert C. Martin
- Test-Driven Development de Kent Beck
- Clean Code de Robert C. Martin

## 📞 Soporte

Para preguntas o problemas:
- Abrir un issue en GitHub
- Revisar la documentación en `/docs`

---

**Desarrollado con ❤️ usando TDD y principios SOLID**