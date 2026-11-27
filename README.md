# StockPYME — Sistema de Inventario para PYMEs

Proyecto backend desarrollado con Python, Django y Django REST Framework para la
asignatura de Programación Backend (INACAP). Es un proyecto **acumulativo**:

- **Evaluación 1:** estructura inicial, página de bienvenida y página 404.
- **Evaluación 2:** modelo de datos, migraciones, API REST (serializers, ViewSets y router) y variables de entorno.
- **Evaluación 3:** CRUD web completo con vistas basadas en clases (CBV), formularios `ModelForm` con widgets y navegación.

**Problema que resuelve:** una PYME necesita centralizar el seguimiento de su inventario
de productos, controlar el stock por bodega, mantener un histórico de movimientos
(entradas de proveedores, salidas a clientes, ajustes) y dejar un registro de auditoría.

## Arquitectura del proyecto

```
IEI_N4_C1-main/
├── core/                      # Núcleo Django
│   ├── settings.py            # Configuración (MySQL y DEBUG vía .env, DRF, static)
│   ├── urls.py                # Enrutador principal del proyecto
│   └── wsgi.py / asgi.py
├── biblio_app/                # Aplicación del proyecto
│   ├── models.py              # Modelo de datos (11 entidades)
│   ├── forms.py               # Formularios ModelForm con widgets (Evaluación 3)
│   ├── views.py               # CBV (List/Create/Update/Detail/Delete) + ViewSets de la API
│   ├── serializer.py          # Serializadores DRF (Modelo -> JSON)
│   ├── urls.py                # Router de la API + rutas del CRUD web
│   ├── admin.py               # Registro de modelos en el panel admin
│   ├── templates/             # base.html, inicio.html, 404.html
│   │   └── biblio_app/<entidad>/   # listado, crear/modificar, detalle y eliminar
│   └── migrations/
├── static/                    # Bootstrap (tema Flatly), jQuery y DataTables
├── sql/                       # Scripts SQL: crear BD, usuario y permisos
├── manage.py
├── requirements.txt
├── .env                       # Variables de entorno (se incluye por exigencia de la evaluación)
└── .env.example
```

## Modelo de datos

| Entidad | Propósito |
|---|---|
| `Rol` | Perfiles de acceso (Administrador, Proveedor, etc.) |
| `Usuario` | Usuario del sistema, asociado a un `Rol` (contraseña guardada encriptada) |
| `Proveedor` | Empresas que abastecen productos |
| `Cliente` | Destinatarios de salidas/ventas de stock |
| `Categoria` | Clasificación de productos |
| `Bodega` | Ubicaciones físicas de almacenamiento |
| `Producto` | Catálogo (SKU, precio, stock mínimo, fecha de vencimiento) |
| `Inventario` | Stock actual de un producto en una bodega |
| `TipoMovimiento` | Catálogo de movimientos (Entrada, Salida, Ajuste, Devolución) |
| `MovimientoInventario` | Histórico de cada movimiento de stock |
| `Auditoria` | Registro de acciones relevantes del sistema |

## CRUD web con vistas basadas en clases (Evaluación 3)

**Las 11 entidades cuentan con las 5 vistas** (`ListView`, `DetailView`, `CreateView`,
`UpdateView` y `DeleteView`). **No se omitió ninguna vista**, por lo tanto no hay justificaciones
de omisión que documentar. El borrado es **físico, con confirmación previa**.

Las rutas siguen el patrón del repositorio de la asignatura (`/biblio_app/grupo_<entidad>/...`):

| Entidad | Listado (ListView) | Crear (CreateView) | Detalle (DetailView) | Modificar (UpdateView) | Eliminar (DeleteView) |
|---|---|---|---|---|---|
| Rol | `/biblio_app/grupo_rol/listado_roles` | `.../crear_rol` | `.../<id>/detalle_rol` | `.../<id>/modificar_rol` | `.../<id>/eliminar_rol` |
| Proveedor | `/biblio_app/grupo_proveedor/listado_proveedores` | `.../crear_proveedor` | `.../<id>/detalle_proveedor` | `.../<id>/modificar_proveedor` | `.../<id>/eliminar_proveedor` |
| Cliente | `/biblio_app/grupo_cliente/listado_clientes` | `.../crear_cliente` | `.../<id>/detalle_cliente` | `.../<id>/modificar_cliente` | `.../<id>/eliminar_cliente` |
| Usuario | `/biblio_app/grupo_usuario/listado_usuarios` | `.../crear_usuario` | `.../<id>/detalle_usuario` | `.../<id>/modificar_usuario` | `.../<id>/eliminar_usuario` |
| Categoría | `/biblio_app/grupo_categoria/listado_categorias` | `.../crear_categoria` | `.../<id>/detalle_categoria` | `.../<id>/modificar_categoria` | `.../<id>/eliminar_categoria` |
| Bodega | `/biblio_app/grupo_bodega/listado_bodegas` | `.../crear_bodega` | `.../<id>/detalle_bodega` | `.../<id>/modificar_bodega` | `.../<id>/eliminar_bodega` |
| Producto | `/biblio_app/grupo_producto/listado_productos` | `.../crear_producto` | `.../<id>/detalle_producto` | `.../<id>/modificar_producto` | `.../<id>/eliminar_producto` |
| Inventario | `/biblio_app/grupo_inventario/listado_inventarios` | `.../crear_inventario` | `.../<id>/detalle_inventario` | `.../<id>/modificar_inventario` | `.../<id>/eliminar_inventario` |
| Tipo de Movimiento | `/biblio_app/grupo_tipo_movimiento/listado_tipos_movimiento` | `.../crear_tipo_movimiento` | `.../<id>/detalle_tipo_movimiento` | `.../<id>/modificar_tipo_movimiento` | `.../<id>/eliminar_tipo_movimiento` |
| Movimiento de Inventario | `/biblio_app/grupo_movimiento/listado_movimientos` | `.../crear_movimiento` | `.../<id>/detalle_movimiento` | `.../<id>/modificar_movimiento` | `.../<id>/eliminar_movimiento` |
| Auditoría | `/biblio_app/grupo_auditoria/listado_auditorias` | `.../crear_auditoria` | `.../<id>/detalle_auditoria` | `.../<id>/modificar_auditoria` | `.../<id>/eliminar_auditoria` |

- **Formularios (`forms.py`):** un `ModelForm` por entidad, con `fields` definidos explícitamente y
  widgets personalizados (`TextInput`, `NumberInput`, `EmailInput`, `PasswordInput`, `DateInput`,
  `Select`, `Textarea`, `CheckboxInput`) con atributos `class`, `placeholder` y `rows`.
  Ningún formulario se define dentro de `views.py`.
- **Plantillas:** el mismo template sirve para crear y modificar (`UpdateView` precarga los datos del registro).
- **Eliminación:** `DeleteView` muestra una página de confirmación (formulario `POST` y botón *Cancelar*).
- **Integridad referencial:** todas las `ForeignKey` usan `on_delete=models.PROTECT`. Si un registro tiene
  datos asociados (por ejemplo, una categoría con productos), no se elimina y se informa al usuario con un mensaje.
- **Navegación:** menú superior (`base.html`) con acceso a todas las pantallas, y botones de
  *Detalle / Editar / Eliminar* en cada listado.
- **Vista pública:** la página de bienvenida (`/`) es la única vista pública obligatoria.

## API REST (Evaluación 2)

Sigue operativa en `http://127.0.0.1:8000/biblio_app/` con CRUD completo
(`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) para las 11 entidades:
`roles`, `proveedores`, `clientes`, `usuarios`, `categorias`, `bodegas`, `productos`,
`inventario`, `tipos-movimiento`, `movimientos` y `auditoria`.

## Instalación y ejecución

1. Clonar el repositorio y ubicarse en la carpeta del proyecto:
   ```
   git clone <url-del-repositorio>
   cd <carpeta-del-proyecto>
   ```
2. Crear y activar el ambiente virtual:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Instalar las dependencias:
   ```
   pip install -r requirements.txt
   ```
4. Crear la base de datos en MySQL ejecutando en orden los scripts de `sql/`:
   `01_crear_base_datos.sql`, `02_crear_usuario.sql` y `03_asignar_permisos.sql`.
5. Variables de entorno: el archivo `.env` contiene `SECRET_KEY`, `DEBUG` y los datos de
   conexión (`NAME`, `HOST`, `PORT`, `USER`, `PASSWORD`). Deben coincidir con los scripts SQL.
6. Generar y aplicar las migraciones:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```
7. Levantar el servidor:
   ```
   python manage.py runserver
   ```
8. Abrir `http://127.0.0.1:8000/` (bienvenida), el menú superior para navegar el CRUD, o
   `http://127.0.0.1:8000/biblio_app/` para la API.

## Notas técnicas

- `SECRET_KEY`, `DEBUG` y las credenciales de la base de datos se leen con `python-decouple`
  desde `.env`; no están escritas en `settings.py`.
- `DATABASES` apunta a MySQL (`django.db.backends.mysql`).
- Los archivos estáticos (Bootstrap, jQuery, DataTables) se sirven desde la carpeta `static/`
  mediante `STATICFILES_DIRS`; con `DEBUG=True` el servidor de desarrollo los entrega automáticamente.
- Las contraseñas de `Usuario` nunca se almacenan en texto plano: el modelo las encripta al guardar.
