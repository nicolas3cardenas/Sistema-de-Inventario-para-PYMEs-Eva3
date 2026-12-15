from django.urls import path,include
from rest_framework import routers
from biblio_app import views, view_sets

enrutador = routers.DefaultRouter()

enrutador.register(r'proveedores', view_sets.ProveedorViewSet)
enrutador.register(r'clientes', view_sets.ClienteViewSet)
enrutador.register(r'usuarios', view_sets.UsuarioViewSet)
enrutador.register(r'categorias', view_sets.CategoriaViewSet)
enrutador.register(r'bodegas', view_sets.BodegaViewSet)
enrutador.register(r'productos', view_sets.ProductoViewSet)
enrutador.register(r'inventario', view_sets.InventarioViewSet)
enrutador.register(r'tipos-movimiento', view_sets.TipoMovimientoViewSet)
enrutador.register(r'movimientos', view_sets.MovimientoInventarioViewSet)
enrutador.register(r'auditoria', view_sets.AuditoriaViewSet)

urlpatterns = [
    path('',include(enrutador.urls)),
    path('grupo/listado_grupos', views.ListadoGrupos.as_view(), name='listado_grupos'),
    path('grupo/crear_grupo', views.CrearGrupo.as_view(), name='crear_grupo'),
    path('grupo/<int:pk>/actualizar_grupo', views.ActualizarGrupo.as_view(), name='actualizar_grupo'),
    path('grupo/<int:pk>/detalle_grupo', views.DetalleGrupo.as_view(), name='detalle_grupo'),
    path('grupo/<int:pk>/eliminar_grupo', views.EliminarGrupo.as_view(), name='eliminar_grupo'),
    path('grupo_proveedor/listado_proveedores', views.ProveedorListView.as_view(), name='listado_proveedores'),
    path('grupo_proveedor/crear_proveedor', views.ProveedorCreateView.as_view(), name='crear_proveedor'),
    path('grupo_proveedor/<int:pk>/modificar_proveedor', views.EditarProveedor.as_view(), name='modificar_proveedor'),
    path('grupo_proveedor/<int:pk>/detalle_proveedor', views.DetalleProveedor.as_view(), name='detalle_proveedor'),
    path('grupo_proveedor/<int:pk>/eliminar_proveedor', views.EliminarProveedor.as_view(), name='eliminar_proveedor'),
    path('grupo_cliente/listado_clientes', views.ClienteListView.as_view(), name='listado_clientes'),
    path('grupo_cliente/crear_cliente', views.ClienteCreateView.as_view(), name='crear_cliente'),
    path('grupo_cliente/<int:pk>/modificar_cliente', views.EditarCliente.as_view(), name='modificar_cliente'),
    path('grupo_cliente/<int:pk>/detalle_cliente', views.DetalleCliente.as_view(), name='detalle_cliente'),
    path('grupo_cliente/<int:pk>/eliminar_cliente', views.EliminarCliente.as_view(), name='eliminar_cliente'),
    path('grupo_usuario/listado_usuarios', views.UsuarioListView.as_view(), name='listado_usuarios'),
    path('grupo_usuario/crear_usuario', views.UsuarioCreateView.as_view(), name='crear_usuario'),
    path('grupo_usuario/<int:pk>/modificar_usuario', views.EditarUsuario.as_view(), name='modificar_usuario'),
    path('grupo_usuario/<int:pk>/detalle_usuario', views.DetalleUsuario.as_view(), name='detalle_usuario'),
    path('grupo_usuario/<int:pk>/eliminar_usuario', views.EliminarUsuario.as_view(), name='eliminar_usuario'),
    path('grupo_categoria/listado_categorias', views.CategoriaListView.as_view(), name='listado_categorias'),
    path('grupo_categoria/crear_categoria', views.CategoriaCreateView.as_view(), name='crear_categoria'),
    path('grupo_categoria/<int:pk>/modificar_categoria', views.EditarCategoria.as_view(), name='modificar_categoria'),
    path('grupo_categoria/<int:pk>/detalle_categoria', views.DetalleCategoria.as_view(), name='detalle_categoria'),
    path('grupo_categoria/<int:pk>/eliminar_categoria', views.EliminarCategoria.as_view(), name='eliminar_categoria'),
    path('grupo_bodega/listado_bodegas', views.BodegaListView.as_view(), name='listado_bodegas'),
    path('grupo_bodega/crear_bodega', views.BodegaCreateView.as_view(), name='crear_bodega'),
    path('grupo_bodega/<int:pk>/modificar_bodega', views.EditarBodega.as_view(), name='modificar_bodega'),
    path('grupo_bodega/<int:pk>/detalle_bodega', views.DetalleBodega.as_view(), name='detalle_bodega'),
    path('grupo_bodega/<int:pk>/eliminar_bodega', views.EliminarBodega.as_view(), name='eliminar_bodega'),
    path('grupo_producto/listado_productos', views.ProductoListView.as_view(), name='listado_productos'),
    path('grupo_producto/crear_producto', views.ProductoCreateView.as_view(), name='crear_producto'),
    path('grupo_producto/<int:pk>/modificar_producto', views.EditarProducto.as_view(), name='modificar_producto'),
    path('grupo_producto/<int:pk>/detalle_producto', views.DetalleProducto.as_view(), name='detalle_producto'),
    path('grupo_producto/<int:pk>/eliminar_producto', views.EliminarProducto.as_view(), name='eliminar_producto'),
    path('grupo_inventario/listado_inventarios', views.InventarioListView.as_view(), name='listado_inventarios'),
    path('grupo_inventario/crear_inventario', views.InventarioCreateView.as_view(), name='crear_inventario'),
    path('grupo_inventario/<int:pk>/modificar_inventario', views.EditarInventario.as_view(), name='modificar_inventario'),
    path('grupo_inventario/<int:pk>/detalle_inventario', views.DetalleInventario.as_view(), name='detalle_inventario'),
    path('grupo_inventario/<int:pk>/eliminar_inventario', views.EliminarInventario.as_view(), name='eliminar_inventario'),
    path('grupo_tipo_movimiento/listado_tipos_movimiento', views.TipoMovimientoListView.as_view(), name='listado_tipos_movimiento'),
    path('grupo_tipo_movimiento/crear_tipo_movimiento', views.TipoMovimientoCreateView.as_view(), name='crear_tipo_movimiento'),
    path('grupo_tipo_movimiento/<int:pk>/modificar_tipo_movimiento', views.EditarTipoMovimiento.as_view(), name='modificar_tipo_movimiento'),
    path('grupo_tipo_movimiento/<int:pk>/detalle_tipo_movimiento', views.DetalleTipoMovimiento.as_view(), name='detalle_tipo_movimiento'),
    path('grupo_tipo_movimiento/<int:pk>/eliminar_tipo_movimiento', views.EliminarTipoMovimiento.as_view(), name='eliminar_tipo_movimiento'),
    path('grupo_movimiento/listado_movimientos', views.MovimientoInventarioListView.as_view(), name='listado_movimientos'),
    path('grupo_movimiento/crear_movimiento', views.MovimientoInventarioCreateView.as_view(), name='crear_movimiento'),
    path('grupo_movimiento/<int:pk>/modificar_movimiento', views.EditarMovimientoInventario.as_view(), name='modificar_movimiento'),
    path('grupo_movimiento/<int:pk>/detalle_movimiento', views.DetalleMovimientoInventario.as_view(), name='detalle_movimiento'),
    path('grupo_movimiento/<int:pk>/eliminar_movimiento', views.EliminarMovimientoInventario.as_view(), name='eliminar_movimiento'),
    path('grupo_auditoria/listado_auditorias', views.AuditoriaListView.as_view(), name='listado_auditorias'),
    path('grupo_auditoria/crear_auditoria', views.AuditoriaCreateView.as_view(), name='crear_auditoria'),
    path('grupo_auditoria/<int:pk>/modificar_auditoria', views.EditarAuditoria.as_view(), name='modificar_auditoria'),
    path('grupo_auditoria/<int:pk>/detalle_auditoria', views.DetalleAuditoria.as_view(), name='detalle_auditoria'),
    path('grupo_auditoria/<int:pk>/eliminar_auditoria', views.EliminarAuditoria.as_view(), name='eliminar_auditoria')
]
