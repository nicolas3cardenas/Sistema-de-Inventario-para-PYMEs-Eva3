# StockPYME — Sistema de Inventario para PYMEs

Proyecto backend desarrollado con Python, Django y Django REST Framework para la
asignatura de Programación Backend (INACAP). Es un proyecto **acumulativo**:

- **Evaluación 1:** estructura inicial, página de bienvenida y página 404.
- **Evaluación 2:** modelo de datos, migraciones, API REST (serializers, ViewSets y router) y variables de entorno.
- **Evaluación 3:** CRUD web con vistas basadas en clases (CBV), formularios `ModelForm` con widgets y navegación.
- **Evaluación 4:** autenticación con sesiones, permisos por modelo, grupos y documentación de la API con Swagger y ReDoc.

**Problema que resuelve:** una PYME necesita centralizar el seguimiento de su inventario de productos,
controlar el stock por bodega, mantener un histórico de movimientos (entradas de proveedores, salidas a
clientes, ajustes) y dejar un registro de auditoría, controlando qué puede hacer cada usuario.

## Arquitectura del proyecto

```
├── core/                      # Núcleo Django
│   ├── settings.py            # Configuración (MySQL, DEBUG y SECRET_KEY vía .env, auth, sesiones, DRF)
│   └── urls.py                # Rutas del proyecto: admin, login, logout, Swagger y ReDoc
├── biblio_app/                # Aplicación del proyecto
│   ├── models.py              # Modelo de datos (10 entidades; Usuario extiende AbstractUser)
│   ├── forms.py               # Formularios ModelForm con widgets, incluye FormularioGrupo
│   ├── views.py               # CBV protegidas con LoginRequiredMixin y PermissionRequiredMixin
│   ├── view_sets.py           # ViewSets de la API REST
│   ├── serializer.py          # Serializadores DRF
│   ├── urls.py                # Router de la API y rutas del CRUD web
│   ├── admin.py               # Modelos registrados en /admin/
│   └── templates/             # base, inicio, 403, 404, registration/login.html y plantillas por entidad
├── static/                    # Bootstrap (tema Flatly), jQuery y DataTables
├── sql/                       # Scripts SQL: crear BD, usuario y permisos
├── requirements.txt
├── .env.example               # Plantilla de variables de entorno (el .env real NO se sube)
└── manage.py
```

## Autenticación y sesiones

- `Usuario` extiende `AbstractUser` y se declara como `AUTH_USER_MODEL = 'biblio_app.Usuario'`.
- **Login:** `/login/` (`LoginView`, plantilla `registration/login.html`). Tras iniciar sesión se vuelve a la página solicitada (`next`).
- **Logout:** botón *Cerrar sesión* del menú, que envía un formulario `POST` a `/logout/` (`LogoutView`).
- **Sesiones** guardadas en la base de datos: expiran a la hora (`SESSION_COOKIE_AGE = 3600`) o al cerrar el navegador.
  La bienvenida usa `request.session` para guardar el mensaje de bienvenida y un contador de visitas, que se limpia al cerrar sesión.
- La página de bienvenida (`/`) es la única vista pública; el resto exige iniciar sesión.

## Permisos y grupos

- Cada vista del CRUD usa `LoginRequiredMixin` + `PermissionRequiredMixin` y declara su permiso:
  consultar (`view`) para listado y detalle, `add` para crear, `change` para modificar y `delete` para eliminar
  (por ejemplo `biblio_app.view_producto`, `biblio_app.add_producto`).
- Sin sesión iniciada se redirige a `/login/`. Con sesión pero sin el permiso se responde **403** con una página propia.
- El menú y los botones de cada pantalla solo se muestran si el usuario tiene el permiso (`perms` en las plantillas).
  Ocultar un botón no protege la URL: la autorización real se aplica en cada vista.
- **Grupos:** se administran en *Administración → Grupos y Permisos* (CRUD con `FormularioGrupo`: nombre, permisos y usuarios)
  y también desde `/admin/`. El perfil de acceso de un usuario es el conjunto de grupos a los que pertenece.
- La API REST usa `SessionAuthentication` y `DjangoModelPermissions`: exige sesión y los mismos permisos del modelo.

Grupos sugeridos para probar el sistema:

| Grupo | Permisos |
|---|---|
| Administradores | Todos los permisos de la aplicación y de grupos |
| Bodega | Ver productos y bodegas; ver, agregar y modificar inventario y movimientos |
| Consulta | Solo permisos `view` de la aplicación |

## CRUD web (rutas bajo `/biblio_app/`)

| Entidad | Listado | Crear | Detalle | Modificar | Eliminar |
|---|---|---|---|---|---|
| Proveedor | `grupo_proveedor/listado_proveedores` | `grupo_proveedor/crear_proveedor` | `grupo_proveedor/<id>/detalle_proveedor` | `grupo_proveedor/<id>/modificar_proveedor` | `grupo_proveedor/<id>/eliminar_proveedor` |
| Cliente | `grupo_cliente/listado_clientes` | `grupo_cliente/crear_cliente` | `grupo_cliente/<id>/detalle_cliente` | `grupo_cliente/<id>/modificar_cliente` | `grupo_cliente/<id>/eliminar_cliente` |
| Usuario | `grupo_usuario/listado_usuarios` | `grupo_usuario/crear_usuario` | `grupo_usuario/<id>/detalle_usuario` | `grupo_usuario/<id>/modificar_usuario` | `grupo_usuario/<id>/eliminar_usuario` |
| Categoría | `grupo_categoria/listado_categorias` | `grupo_categoria/crear_categoria` | `grupo_categoria/<id>/detalle_categoria` | `grupo_categoria/<id>/modificar_categoria` | `grupo_categoria/<id>/eliminar_categoria` |
| Bodega | `grupo_bodega/listado_bodegas` | `grupo_bodega/crear_bodega` | `grupo_bodega/<id>/detalle_bodega` | `grupo_bodega/<id>/modificar_bodega` | `grupo_bodega/<id>/eliminar_bodega` |
| Producto | `grupo_producto/listado_productos` | `grupo_producto/crear_producto` | `grupo_producto/<id>/detalle_producto` | `grupo_producto/<id>/modificar_producto` | `grupo_producto/<id>/eliminar_producto` |
| Inventario | `grupo_inventario/listado_inventarios` | `grupo_inventario/crear_inventario` | `grupo_inventario/<id>/detalle_inventario` | `grupo_inventario/<id>/modificar_inventario` | `grupo_inventario/<id>/eliminar_inventario` |
| Tipo de Movimiento | `grupo_tipo_movimiento/listado_tipos_movimiento` | `grupo_tipo_movimiento/crear_tipo_movimiento` | `grupo_tipo_movimiento/<id>/detalle_tipo_movimiento` | `grupo_tipo_movimiento/<id>/modificar_tipo_movimiento` | `grupo_tipo_movimiento/<id>/eliminar_tipo_movimiento` |
| Movimiento de Inventario | `grupo_movimiento/listado_movimientos` | `grupo_movimiento/crear_movimiento` | `grupo_movimiento/<id>/detalle_movimiento` | `grupo_movimiento/<id>/modificar_movimiento` | `grupo_movimiento/<id>/eliminar_movimiento` |
| Auditoría | `grupo_auditoria/listado_auditorias` | `grupo_auditoria/crear_auditoria` | `grupo_auditoria/<id>/detalle_auditoria` | `grupo_auditoria/<id>/modificar_auditoria` | `grupo_auditoria/<id>/eliminar_auditoria` |
| Grupo | `grupo/listado_grupos` | `grupo/crear_grupo` | `grupo/<id>/detalle_grupo` | `grupo/<id>/actualizar_grupo` | `grupo/<id>/eliminar_grupo` |

Las `ForeignKey` usan `on_delete=models.PROTECT`: un registro con datos asociados no se elimina y se informa al usuario.

## API REST y documentación

- API: `http://127.0.0.1:8000/biblio_app/` (productos, inventario, movimientos, usuarios, etc.), con CRUD completo.
- **Swagger:** `http://127.0.0.1:8000/swagger/`
- **ReDoc:** `http://127.0.0.1:8000/redoc/`
- La documentación se genera con `drf-yasg` y es pública; para probar operaciones desde Swagger hay que iniciar sesión en `/login/`.

## Instalación y ejecución

1. Clonar el repositorio y crear el ambiente virtual:
   ```
   git clone <url-del-repositorio>
   cd <carpeta-del-proyecto>
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Crear la base de datos en MySQL ejecutando en orden los scripts de `sql/`.
3. Variables de entorno: copiar `.env.example` como `.env` y completar `SECRET_KEY` y las credenciales
   (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`). Deben coincidir con los scripts SQL.
4. Aplicar las migraciones y crear el administrador:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Levantar el servidor con `python manage.py runserver` e iniciar sesión en `http://127.0.0.1:8000/login/`.
6. Con el administrador crear los grupos (*Grupos y Permisos*) y los usuarios (*Usuarios*), asignando cada usuario a su grupo.

## Seguridad

- `SECRET_KEY`, `DEBUG` y las credenciales de la base de datos se leen con `python-decouple` desde `.env`.
  No están escritas en `settings.py` y el archivo `.env` está en `.gitignore`.
- Las contraseñas se guardan encriptadas (`set_password`) y se validan con `AUTH_PASSWORD_VALIDATORS`.
  La API nunca devuelve la contraseña ni expone permisos de superusuario.
