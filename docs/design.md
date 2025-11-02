# Documentación de Diseño - Sistema de Gestión de Tareas

## 1. Visión General del Sistema

### 1.1 Propósito
Sistema de gestión de tareas (TODO List) desarrollado aplicando metodología TDD (Test-Driven Development) y principios SOLID para garantizar código de alta calidad, mantenible y extensible.

### 1.2 Objetivos
- Gestionar tareas con estados y prioridades
- Aplicar principios de Clean Code
- Lograr cobertura de tests > 80%
- Implementar arquitectura escalable

## 2. Arquitectura del Sistema

### 2.1 Diagrama de Clases

```
┌─────────────────────────┐
│      TaskManager        │
├─────────────────────────┤
│ - _tasks: Dict[int,Task]│
│ - _next_id: int         │
├─────────────────────────┤
│ + add_task()            │
│ + update_task()         │
│ + delete_task()         │
│ + get_task()            │
│ + get_by_status()       │
│ + get_by_priority()     │
│ + search_by_title()     │
└────────┬────────────────┘
         │ manages
         │ 1..*
         ▼
┌─────────────────────────┐
│         Task            │
├─────────────────────────┤
│ - id: int               │
│ - title: str            │
│ - priority: Priority    │
│ - status: Status        │
│ - description: str      │
│ - created_at: datetime  │
│ - updated_at: datetime  │
├─────────────────────────┤
│ + update_status()       │
│ + update_priority()     │
│ + update_title()        │
│ + is_completed()        │
│ + is_active()           │
│ + to_dict()             │
└─────────────────────────┘
         │ uses
         ├──────────┬───────────┐
         ▼          ▼           ▼
    ┌─────────┐ ┌────────┐ ┌─────────┐
    │Priority │ │ Status │ │datetime │
    │  Enum   │ │  Enum  │ │         │
    └─────────┘ └────────┘ └─────────┘
```

### 2.2 Patrones de Diseño

#### Repository Pattern (Implícito)
- `TaskManager` actúa como repositorio
- Abstrae el almacenamiento de tareas
- Proporciona interfaz limpia para operaciones CRUD

#### Value Objects
- `Priority` y `Status` como Enums
- Inmutables y con validación intrínseca

## 3. Principios SOLID Aplicados

### 3.1 Single Responsibility Principle (SRP)

**Task Class**
- Responsabilidad única: Representar una tarea individual
- Validar sus propios datos
- Gestionar su propio estado

**TaskManager Class**
- Responsabilidad única: Gestionar colección de tareas
- Operaciones CRUD
- Búsqueda y filtrado

### 3.2 Open/Closed Principle (OCP)

**Extensibilidad sin Modificación**
```python
# Sistema abierto a extensión mediante nuevos estados
class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    # Fácil agregar: BLOCKED = "blocked"
```

**Nuevas Prioridades**
```python
# Extensible sin modificar código existente
class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4
    # Fácil agregar: CRITICAL = 5
```

### 3.3 Liskov Substitution Principle (LSP)

**Dataclass como Base**
- `Task` usa `@dataclass` que garantiza comportamiento consistente
- Métodos preservan contratos esperados

### 3.4 Interface Segregation Principle (ISP)

**Interfaces Específicas**
- Métodos específicos para cada tipo de operación
- No fuerza implementación de métodos innecesarios
- Ejemplo: `is_completed()` vs `is_active()` - cada uno con propósito específico

### 3.5 Dependency Inversion Principle (DIP)

**Dependencia de Abstracciones**
```python
# TaskManager depende de abstracción (Enum) no implementación
def get_by_status(self, status: Status) -> List[Task]:
    # Status es abstracción (Enum)
```

## 4. Decisiones de Diseño

### 4.1 Uso de Dataclass

**Justificación**
```python
@dataclass
class Task:
    id: int
    title: str
    # ...
```

**Ventajas:**
- Generación automática de `__init__`, `__repr__`, `__eq__`
- Menos código boilerplate
- Type hints integrados
- Compatible con validación personalizada via `__post_init__`

### 4.2 Enums para Estados y Prioridades

**Justificación**
```python
class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4
```

**Ventajas:**
- Type-safe: Previene valores inválidos
- Auto-documentado: Valores claros
- Comparable: `Priority.URGENT.value > Priority.HIGH.value`
- IDE support: Autocompletado

### 4.3 Diccionario para Almacenamiento

**Justificación**
```python
self._tasks: Dict[int, Task] = {}
```

**Ventajas:**
- O(1) para búsqueda por ID
- Flexibilidad para filtros
- Simple de implementar
- Escalable a persistencia (DB, JSON)

### 4.4 Validaciones en Constructor

**Justificación**
```python
def __post_init__(self):
    self._validate()
```

**Ventajas:**
- Fail-fast: Errores inmediatos
- Estado consistente garantizado
- Previene corrupción de datos

## 5. Estrategia de Testing

### 5.1 Pirámide de Testing

```
        /\
       /  \
      / E2E\      (Ninguno - Fuera de alcance)
     /______\
    /        \
   /Integration\  (Tests de flujos completos)
  /____________\
 /              \
/  Unit Tests    \ (Mayoría - TDD)
/________________\
```

### 5.2 Cobertura de Tests

**Task (test_task.py)**
- Creación: 7 tests
- Actualización: 7 tests
- Consultas: 6 tests
- Serialización: 3 tests
- Enums: 5 tests
- **Total: 28 tests**

**TaskManager (test_manager.py)**
- Creación: 2 tests
- CRUD: 22 tests
- Filtros: 8 tests
- Búsqueda: 5 tests
- Conteo: 3 tests
- Ordenamiento: 2 tests
- Integración: 1 test
- **Total: 43 tests**

**Total General: 71 tests**

### 5.3 Patrón AAA (Arrange-Act-Assert)

**Ejemplo Consistente**
```python
def test_add_task_with_title_only(self):
    # Arrange - Preparar datos
    manager = TaskManager()
    
    # Act - Ejecutar acción
    task = manager.add_task("New Task")
    
    # Assert - Verificar resultado
    assert task.id == 1
    assert task.title == "New Task"
```

### 5.4 Casos de Test

**Casos Felices (Happy Path)**
- Operaciones exitosas
- Flujos normales

**Casos de Error**
- Validaciones
- Valores inválidos
- Estados inconsistentes

**Casos Límite (Edge Cases)**
- Listas vacías
- Búsquedas sin resultados
- Valores extremos

## 6. Flujo TDD Aplicado

### 6.1 Ciclo Red-Green-Refactor

```
┌─────────────┐
│   Red       │  1. Escribir test que falle
│   (Test)    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Green     │  2. Código mínimo para pasar
│   (Code)    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Refactor   │  3. Mejorar sin romper tests
│  (Improve)  │
└──────┬──────┘
       │
       └──────┐
              │
       ┌──────▼──────┐
       │   Commit    │  4. Guardar progreso
       └─────────────┘
```

### 6.2 Ejemplo de Implementación TDD

**Paso 1: Test (RED)**
```python
def test_add_task_with_title_only(self):
    manager = TaskManager()
    task = manager.add_task("New Task")
    assert task.id == 1
```

**Paso 2: Implementación (GREEN)**
```python
def add_task(self, title: str) -> Task:
    task = Task(id=self._next_id, title=title)
    self._tasks[task.id] = task
    self._next_id += 1
    return task
```

**Paso 3: Refactor**
```python
def add_task(self, title: str, priority: Priority = Priority.MEDIUM) -> Task:
    if not title or not title.strip():
        raise ValueError("El título no puede estar vacío")
    
    task = Task(
        id=self._next_id,
        title=title.strip(),
        priority=priority
    )
    self._tasks[task.id] = task
    self._next_id += 1
    return task
```

## 7. Manejo de Errores

### 7.1 Estrategia de Validación

**Validación Temprana**
```python
def _validate(self):
    if not self.title or not self.title.strip():
        raise ValueError("El título no puede estar vacío")
    
    if self.id < 0:
        raise ValueError("El ID debe ser un número positivo")
```

**Ventajas:**
- Fail-fast
- Mensajes claros
- Estado consistente

### 7.2 Tipos de Excepciones

**ValueError**
- Valores fuera de rango
- Strings vacíos
- IDs negativos

**TypeError**
- Tipos incorrectos
- Enums inválidos

## 8. Escalabilidad y Extensibilidad

### 8.1 Puntos de Extensión

**Nuevos Estados**
```python
class Status(Enum):
    # Estados actuales
    PENDING = "pending"
    # Fácil agregar:
    BLOCKED = "blocked"
    DEFERRED = "deferred"
```

**Nuevos Filtros**
```python
def get_by_date_range(self, start: datetime, end: datetime) -> List[Task]:
    return [
        task for task in self._tasks.values()
        if start <= task.created_at <= end
    ]
```

**Persistencia**
```python
class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task) -> None:
        pass
    
    @abstractmethod
    def load(self, task_id: int) -> Optional[Task]:
        pass

class JSONRepository(TaskRepository):
    # Implementación JSON
    pass

class DatabaseRepository(TaskRepository):
    # Implementación DB
    pass
```

### 8.2 Migración a Persistencia

**Actual: En Memoria**
```python
self._tasks: Dict[int, Task] = {}
```

**Futuro: Base de Datos**
```python
# SQLAlchemy model
class TaskModel(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    # ...
```

## 9. Clean Code Principles

### 9.1 Nombres Significativos

**Variables**
```python
# ❌ Mal
t = Task(1, "x")
m = TaskManager()

# ✅ Bien
task = Task(1, "Buy groceries")
manager = TaskManager()
```

**Funciones**
```python
# ❌ Mal
def get_t(s):
    pass

# ✅ Bien
def get_by_status(status: Status) -> List[Task]:
    pass
```

### 9.2 Funciones Pequeñas

**Regla: Una función = Una responsabilidad**
```python
# ✅ Bien: Cada función hace una cosa
def update_status(self, new_status: Status) -> None:
    """Actualiza el estado de la tarea."""
    if not isinstance(new_status, Status):
        raise TypeError("new_status debe ser una instancia de Status Enum")
    
    self.status = new_status
    self.updated_at = datetime.now()
```

### 9.3 DRY (Don't Repeat Yourself)

**Evitar Duplicación**
```python
# ✅ Reutilización de lógica
def update_status(self, new_status: Status) -> None:
    self._update_timestamp()  # Método reutilizable

def update_priority(self, new_priority: Priority) -> None:
    self._update_timestamp()  # Mismo método

def _update_timestamp(self) -> None:
    self.updated_at = datetime.now()
```

### 9.4 Comentarios y Documentación

**Docstrings Completas**
```python
def update_task(
    self,
    task_id: int,
    title: Optional[str] = None,
    priority: Optional[Priority] = None,
    status: Optional[Status] = None
) -> Optional[Task]:
    """
    Actualiza una tarea existente.
    
    Args:
        task_id: ID de la tarea a actualizar
        title: Nuevo título (opcional)
        priority: Nueva prioridad (opcional)
        status: Nuevo estado (opcional)
        
    Returns:
        La tarea actualizada o None si no existe
        
    Raises:
        ValueError: Si se intenta actualizar con valores inválidos
    """
```

## 10. Métricas de Calidad

### 10.1 Cobertura de Código

**Objetivo: > 80%**
```bash
pytest --cov=src --cov-report=term-missing
```

**Resultados Esperados:**
- `task.py`: ~95%
- `task_manager.py`: ~95%
- Total: ~95%

### 10.2 Complejidad Ciclomática

**Límites:**
- Por función: < 5 (ideal), < 10 (máximo)
- Por clase: < 20

**Medición:**
```bash
pip install radon
radon cc src/ -a
```

### 10.3 Líneas de Código

**Estándares:**
- Función: < 20 líneas
- Clase: < 200 líneas
- Módulo: < 500 líneas

## 11. Mejoras Futuras

### 11.1 Corto Plazo

- [ ] Exportar/Importar JSON
- [ ] Estadísticas de productividad
- [ ] Etiquetas (tags) para tareas
- [ ] Fechas de vencimiento

### 11.2 Mediano Plazo

- [ ] Persistencia en base de datos
- [ ] API REST con FastAPI
- [ ] Autenticación de usuarios
- [ ] Notificaciones

### 11.3 Largo Plazo

- [ ] Frontend web (React)
- [ ] App móvil
- [ ] Colaboración en tiempo real
- [ ] Integraciones (Google Calendar, Slack)

## 12. Conclusiones

### 12.1 Logros

✅ Arquitectura limpia y mantenible
✅ Cobertura de tests > 80%
✅ Principios SOLID aplicados
✅ TDD como metodología
✅ Clean Code en implementación
✅ Documentación completa

### 12.2 Lecciones Aprendidas

1. **TDD acelera el desarrollo**: Tests primero previenen bugs
2. **SOLID facilita mantenimiento**: Cambios localizados
3. **Type hints mejoran calidad**: Errores en tiempo de desarrollo
4. **Validaciones tempranas**: Previenen estados inconsistentes

### 12.3 Recomendaciones

- Mantener cobertura alta (> 80%)
- Refactorizar regularmente
- Documentar decisiones importantes
- Revisar código en equipo
- Automatizar testing con CI/CD

---

**Documento de Diseño v1.0**  
**Última actualización: 2025**