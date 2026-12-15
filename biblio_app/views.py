from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.db.models import ProtectedError
from django.urls import reverse_lazy

from . import models as mod
from . import forms

# Create your views here.
# inicio es una vista basada en función FBV y es pública (no exige iniciar sesión)
def inicio(request):
    # Gestión de sesión: se guarda y se lee información en request.session.
    # Al cerrar sesión (logout) Django limpia esta información.
    if request.user.is_authenticated:
        nombre = request.user.get_full_name() or request.user.username
        request.session['mensaje_bienvenida'] = f'¡Bienvenido, {nombre}!'
        request.session['visitas'] = request.session.get('visitas',0) + 1
    contexto = {
        'mensaje_bienvenida': request.session.get('mensaje_bienvenida'),
        'visitas': request.session.get('visitas'),
    }
    return render(request,'inicio.html',contexto)

# Al usar on_delete=PROTECT, Django no deja eliminar un registro que tenga datos asociados.
# Este mixin captura ese error (ProtectedError) y se lo informa al usuario en vez de mostrar un error 500.
class EliminarProtegidoMixin:
    mensaje_exito = 'Registro eliminado correctamente.'

    def form_valid(self, form):
        try:
            respuesta = super().form_valid(form)
        except ProtectedError:
            messages.error(self.request, 'No se puede eliminar este registro porque tiene datos asociados.')
            return self.render_to_response(self.get_context_data())
        messages.success(self.request, self.mensaje_exito)
        return respuesta

# Cada vista declara el permiso que corresponde a su operación:
# consultar usa view, crear usa add, modificar usa change y eliminar usa delete.
# LoginRequiredMixin va antes de PermissionRequiredMixin y de la vista genérica.
# Sin sesión iniciada se redirige al login; con sesión pero sin permiso se responde 403.

# ------------------------------------------------------------------ Proveedor
class ProveedorListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_proveedor'
    model = mod.Proveedor
    template_name = 'biblio_app/proveedor/listado_proveedores.html'

class ProveedorCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_proveedor'
    model = mod.Proveedor
    form_class = forms.ProveedorForm
    success_url = reverse_lazy('listado_proveedores')
    success_message = 'Proveedor creado correctamente.'
    template_name = 'biblio_app/proveedor/crear_proveedor.html'

class EditarProveedor(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_proveedor'
    model = mod.Proveedor
    form_class = forms.ProveedorForm
    success_url = reverse_lazy('listado_proveedores')
    success_message = 'Proveedor modificado correctamente.'
    template_name = 'biblio_app/proveedor/crear_proveedor.html'

class DetalleProveedor(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_proveedor'
    model = mod.Proveedor
    template_name = 'biblio_app/proveedor/detalle_proveedor.html'

class EliminarProveedor(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_proveedor'
    model = mod.Proveedor
    success_url = reverse_lazy('listado_proveedores')
    mensaje_exito = 'Proveedor eliminado correctamente.'
    template_name = 'biblio_app/proveedor/eliminar_proveedor.html'

# ------------------------------------------------------------------ Cliente
class ClienteListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_cliente'
    model = mod.Cliente
    template_name = 'biblio_app/cliente/listado_clientes.html'

class ClienteCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_cliente'
    model = mod.Cliente
    form_class = forms.ClienteForm
    success_url = reverse_lazy('listado_clientes')
    success_message = 'Cliente creado correctamente.'
    template_name = 'biblio_app/cliente/crear_cliente.html'

class EditarCliente(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_cliente'
    model = mod.Cliente
    form_class = forms.ClienteForm
    success_url = reverse_lazy('listado_clientes')
    success_message = 'Cliente modificado correctamente.'
    template_name = 'biblio_app/cliente/crear_cliente.html'

class DetalleCliente(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_cliente'
    model = mod.Cliente
    template_name = 'biblio_app/cliente/detalle_cliente.html'

class EliminarCliente(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_cliente'
    model = mod.Cliente
    success_url = reverse_lazy('listado_clientes')
    mensaje_exito = 'Cliente eliminado correctamente.'
    template_name = 'biblio_app/cliente/eliminar_cliente.html'

# ------------------------------------------------------------------ Usuario
class UsuarioListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_usuario'
    model = mod.Usuario
    template_name = 'biblio_app/usuario/listado_usuarios.html'

class UsuarioCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_usuario'
    model = mod.Usuario
    form_class = forms.UsuarioForm
    success_url = reverse_lazy('listado_usuarios')
    success_message = 'Usuario creado correctamente.'
    template_name = 'biblio_app/usuario/crear_usuario.html'

class EditarUsuario(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_usuario'
    model = mod.Usuario
    form_class = forms.UsuarioForm
    success_url = reverse_lazy('listado_usuarios')
    success_message = 'Usuario modificado correctamente.'
    template_name = 'biblio_app/usuario/crear_usuario.html'

class DetalleUsuario(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_usuario'
    model = mod.Usuario
    template_name = 'biblio_app/usuario/detalle_usuario.html'

class EliminarUsuario(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_usuario'
    model = mod.Usuario
    success_url = reverse_lazy('listado_usuarios')
    mensaje_exito = 'Usuario eliminado correctamente.'
    template_name = 'biblio_app/usuario/eliminar_usuario.html'

# ------------------------------------------------------------------ Categoria
class CategoriaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_categoria'
    model = mod.Categoria
    template_name = 'biblio_app/categoria/listado_categorias.html'

class CategoriaCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_categoria'
    model = mod.Categoria
    form_class = forms.CategoriaForm
    success_url = reverse_lazy('listado_categorias')
    success_message = 'Categoría creado correctamente.'
    template_name = 'biblio_app/categoria/crear_categoria.html'

class EditarCategoria(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_categoria'
    model = mod.Categoria
    form_class = forms.CategoriaForm
    success_url = reverse_lazy('listado_categorias')
    success_message = 'Categoría modificado correctamente.'
    template_name = 'biblio_app/categoria/crear_categoria.html'

class DetalleCategoria(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_categoria'
    model = mod.Categoria
    template_name = 'biblio_app/categoria/detalle_categoria.html'

class EliminarCategoria(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_categoria'
    model = mod.Categoria
    success_url = reverse_lazy('listado_categorias')
    mensaje_exito = 'Categoría eliminado correctamente.'
    template_name = 'biblio_app/categoria/eliminar_categoria.html'

# ------------------------------------------------------------------ Bodega
class BodegaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_bodega'
    model = mod.Bodega
    template_name = 'biblio_app/bodega/listado_bodegas.html'

class BodegaCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_bodega'
    model = mod.Bodega
    form_class = forms.BodegaForm
    success_url = reverse_lazy('listado_bodegas')
    success_message = 'Bodega creado correctamente.'
    template_name = 'biblio_app/bodega/crear_bodega.html'

class EditarBodega(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_bodega'
    model = mod.Bodega
    form_class = forms.BodegaForm
    success_url = reverse_lazy('listado_bodegas')
    success_message = 'Bodega modificado correctamente.'
    template_name = 'biblio_app/bodega/crear_bodega.html'

class DetalleBodega(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_bodega'
    model = mod.Bodega
    template_name = 'biblio_app/bodega/detalle_bodega.html'

class EliminarBodega(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_bodega'
    model = mod.Bodega
    success_url = reverse_lazy('listado_bodegas')
    mensaje_exito = 'Bodega eliminado correctamente.'
    template_name = 'biblio_app/bodega/eliminar_bodega.html'

# ------------------------------------------------------------------ Producto
class ProductoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_producto'
    model = mod.Producto
    template_name = 'biblio_app/producto/listado_productos.html'

class ProductoCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_producto'
    model = mod.Producto
    form_class = forms.ProductoForm
    success_url = reverse_lazy('listado_productos')
    success_message = 'Producto creado correctamente.'
    template_name = 'biblio_app/producto/crear_producto.html'

class EditarProducto(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_producto'
    model = mod.Producto
    form_class = forms.ProductoForm
    success_url = reverse_lazy('listado_productos')
    success_message = 'Producto modificado correctamente.'
    template_name = 'biblio_app/producto/crear_producto.html'

class DetalleProducto(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_producto'
    model = mod.Producto
    template_name = 'biblio_app/producto/detalle_producto.html'

class EliminarProducto(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_producto'
    model = mod.Producto
    success_url = reverse_lazy('listado_productos')
    mensaje_exito = 'Producto eliminado correctamente.'
    template_name = 'biblio_app/producto/eliminar_producto.html'

# ------------------------------------------------------------------ Inventario
class InventarioListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_inventario'
    model = mod.Inventario
    template_name = 'biblio_app/inventario/listado_inventarios.html'

class InventarioCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_inventario'
    model = mod.Inventario
    form_class = forms.InventarioForm
    success_url = reverse_lazy('listado_inventarios')
    success_message = 'Inventario creado correctamente.'
    template_name = 'biblio_app/inventario/crear_inventario.html'

class EditarInventario(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_inventario'
    model = mod.Inventario
    form_class = forms.InventarioForm
    success_url = reverse_lazy('listado_inventarios')
    success_message = 'Inventario modificado correctamente.'
    template_name = 'biblio_app/inventario/crear_inventario.html'

class DetalleInventario(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_inventario'
    model = mod.Inventario
    template_name = 'biblio_app/inventario/detalle_inventario.html'

class EliminarInventario(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_inventario'
    model = mod.Inventario
    success_url = reverse_lazy('listado_inventarios')
    mensaje_exito = 'Inventario eliminado correctamente.'
    template_name = 'biblio_app/inventario/eliminar_inventario.html'

# ------------------------------------------------------------------ TipoMovimiento
class TipoMovimientoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_tipomovimiento'
    model = mod.TipoMovimiento
    template_name = 'biblio_app/tipo_movimiento/listado_tipos_movimiento.html'

class TipoMovimientoCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_tipomovimiento'
    model = mod.TipoMovimiento
    form_class = forms.TipoMovimientoForm
    success_url = reverse_lazy('listado_tipos_movimiento')
    success_message = 'Tipo de Movimiento creado correctamente.'
    template_name = 'biblio_app/tipo_movimiento/crear_tipo_movimiento.html'

class EditarTipoMovimiento(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_tipomovimiento'
    model = mod.TipoMovimiento
    form_class = forms.TipoMovimientoForm
    success_url = reverse_lazy('listado_tipos_movimiento')
    success_message = 'Tipo de Movimiento modificado correctamente.'
    template_name = 'biblio_app/tipo_movimiento/crear_tipo_movimiento.html'

class DetalleTipoMovimiento(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_tipomovimiento'
    model = mod.TipoMovimiento
    template_name = 'biblio_app/tipo_movimiento/detalle_tipo_movimiento.html'

class EliminarTipoMovimiento(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_tipomovimiento'
    model = mod.TipoMovimiento
    success_url = reverse_lazy('listado_tipos_movimiento')
    mensaje_exito = 'Tipo de Movimiento eliminado correctamente.'
    template_name = 'biblio_app/tipo_movimiento/eliminar_tipo_movimiento.html'

# ------------------------------------------------------------------ MovimientoInventario
class MovimientoInventarioListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_movimientoinventario'
    model = mod.MovimientoInventario
    template_name = 'biblio_app/movimiento/listado_movimientos.html'

class MovimientoInventarioCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_movimientoinventario'
    model = mod.MovimientoInventario
    form_class = forms.MovimientoInventarioForm
    success_url = reverse_lazy('listado_movimientos')
    success_message = 'Movimiento creado correctamente.'
    template_name = 'biblio_app/movimiento/crear_movimiento.html'

class EditarMovimientoInventario(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_movimientoinventario'
    model = mod.MovimientoInventario
    form_class = forms.MovimientoInventarioForm
    success_url = reverse_lazy('listado_movimientos')
    success_message = 'Movimiento modificado correctamente.'
    template_name = 'biblio_app/movimiento/crear_movimiento.html'

class DetalleMovimientoInventario(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_movimientoinventario'
    model = mod.MovimientoInventario
    template_name = 'biblio_app/movimiento/detalle_movimiento.html'

class EliminarMovimientoInventario(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_movimientoinventario'
    model = mod.MovimientoInventario
    success_url = reverse_lazy('listado_movimientos')
    mensaje_exito = 'Movimiento eliminado correctamente.'
    template_name = 'biblio_app/movimiento/eliminar_movimiento.html'

# ------------------------------------------------------------------ Auditoria
class AuditoriaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_app.view_auditoria'
    model = mod.Auditoria
    template_name = 'biblio_app/auditoria/listado_auditorias.html'

class AuditoriaCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'biblio_app.add_auditoria'
    model = mod.Auditoria
    form_class = forms.AuditoriaForm
    success_url = reverse_lazy('listado_auditorias')
    success_message = 'Auditoría creado correctamente.'
    template_name = 'biblio_app/auditoria/crear_auditoria.html'

class EditarAuditoria(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'biblio_app.change_auditoria'
    model = mod.Auditoria
    form_class = forms.AuditoriaForm
    success_url = reverse_lazy('listado_auditorias')
    success_message = 'Auditoría modificado correctamente.'
    template_name = 'biblio_app/auditoria/crear_auditoria.html'

class DetalleAuditoria(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_app.view_auditoria'
    model = mod.Auditoria
    template_name = 'biblio_app/auditoria/detalle_auditoria.html'

class EliminarAuditoria(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'biblio_app.delete_auditoria'
    model = mod.Auditoria
    success_url = reverse_lazy('listado_auditorias')
    mensaje_exito = 'Auditoría eliminado correctamente.'
    template_name = 'biblio_app/auditoria/eliminar_auditoria.html'

# ------------------------------------------------------------------ Grupos de Django
# Los grupos reúnen permisos y usuarios. El modelo Group pertenece a la aplicación "auth".
class ListadoGrupos(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'auth.view_group'
    model = Group
    template_name = 'biblio_app/grupo/lista_grupos.html'
    queryset = Group.objects.prefetch_related('permissions','user_set').order_by('name')

class CrearGrupo(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    permission_required = 'auth.add_group'
    model = Group
    form_class = forms.FormularioGrupo
    success_url = reverse_lazy('listado_grupos')
    success_message = 'Grupo creado correctamente.'
    template_name = 'biblio_app/grupo/formulario_grupo.html'

class ActualizarGrupo(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    permission_required = 'auth.change_group'
    model = Group
    form_class = forms.FormularioGrupo
    success_url = reverse_lazy('listado_grupos')
    success_message = 'Grupo modificado correctamente.'
    template_name = 'biblio_app/grupo/formulario_grupo.html'

class DetalleGrupo(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'auth.view_group'
    model = Group
    template_name = 'biblio_app/grupo/detalle_grupo.html'

class EliminarGrupo(LoginRequiredMixin, PermissionRequiredMixin, EliminarProtegidoMixin, DeleteView):
    permission_required = 'auth.delete_group'
    model = Group
    success_url = reverse_lazy('listado_grupos')
    mensaje_exito = 'Grupo eliminado correctamente.'
    template_name = 'biblio_app/grupo/eliminar_grupo.html'
