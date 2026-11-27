from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.db.models import ProtectedError
from rest_framework import viewsets
from django.urls import reverse_lazy

from . import models as mod
from . import serializer as ser
from . import forms

# Create your views here.
# inicio es una vista basada en función FBV
def inicio(request):
    return render(request,'inicio.html')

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

# ------------------------------------------------------------------ Rol
# Creación de vistas basadas en clase
class RolViewSet(viewsets.ModelViewSet):
    queryset = mod.Rol.objects.all()
    serializer_class = ser.RolSerializer

class RolListView(ListView):
    model = mod.Rol
    template_name = 'biblio_app/rol/listado_roles.html'

class RolCreateView(SuccessMessageMixin, CreateView):
    model = mod.Rol
    form_class = forms.RolForm
    success_url = reverse_lazy('listado_roles')
    success_message = 'Rol creado correctamente.'
    template_name = 'biblio_app/rol/crear_rol.html'

class EditarRol(SuccessMessageMixin, UpdateView):
    model = mod.Rol
    form_class = forms.RolForm
    success_url = reverse_lazy('listado_roles')
    success_message = 'Rol modificado correctamente.'
    template_name = 'biblio_app/rol/crear_rol.html'

class DetalleRol(DetailView):
    model = mod.Rol
    template_name = 'biblio_app/rol/detalle_rol.html'

class EliminarRol(EliminarProtegidoMixin, DeleteView):
    model = mod.Rol
    success_url = reverse_lazy('listado_roles')
    mensaje_exito = 'Rol eliminado correctamente.'
    template_name = 'biblio_app/rol/eliminar_rol.html'

# ------------------------------------------------------------------ Proveedor
# Creación de vistas basadas en clase
class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = mod.Proveedor.objects.all()
    serializer_class = ser.ProveedorSerializer

class ProveedorListView(ListView):
    model = mod.Proveedor
    template_name = 'biblio_app/proveedor/listado_proveedores.html'

class ProveedorCreateView(SuccessMessageMixin, CreateView):
    model = mod.Proveedor
    form_class = forms.ProveedorForm
    success_url = reverse_lazy('listado_proveedores')
    success_message = 'Proveedor creado correctamente.'
    template_name = 'biblio_app/proveedor/crear_proveedor.html'

class EditarProveedor(SuccessMessageMixin, UpdateView):
    model = mod.Proveedor
    form_class = forms.ProveedorForm
    success_url = reverse_lazy('listado_proveedores')
    success_message = 'Proveedor modificado correctamente.'
    template_name = 'biblio_app/proveedor/crear_proveedor.html'

class DetalleProveedor(DetailView):
    model = mod.Proveedor
    template_name = 'biblio_app/proveedor/detalle_proveedor.html'

class EliminarProveedor(EliminarProtegidoMixin, DeleteView):
    model = mod.Proveedor
    success_url = reverse_lazy('listado_proveedores')
    mensaje_exito = 'Proveedor eliminado correctamente.'
    template_name = 'biblio_app/proveedor/eliminar_proveedor.html'

# ------------------------------------------------------------------ Cliente
# Creación de vistas basadas en clase
class ClienteViewSet(viewsets.ModelViewSet):
    queryset = mod.Cliente.objects.all()
    serializer_class = ser.ClienteSerializer

class ClienteListView(ListView):
    model = mod.Cliente
    template_name = 'biblio_app/cliente/listado_clientes.html'

class ClienteCreateView(SuccessMessageMixin, CreateView):
    model = mod.Cliente
    form_class = forms.ClienteForm
    success_url = reverse_lazy('listado_clientes')
    success_message = 'Cliente creado correctamente.'
    template_name = 'biblio_app/cliente/crear_cliente.html'

class EditarCliente(SuccessMessageMixin, UpdateView):
    model = mod.Cliente
    form_class = forms.ClienteForm
    success_url = reverse_lazy('listado_clientes')
    success_message = 'Cliente modificado correctamente.'
    template_name = 'biblio_app/cliente/crear_cliente.html'

class DetalleCliente(DetailView):
    model = mod.Cliente
    template_name = 'biblio_app/cliente/detalle_cliente.html'

class EliminarCliente(EliminarProtegidoMixin, DeleteView):
    model = mod.Cliente
    success_url = reverse_lazy('listado_clientes')
    mensaje_exito = 'Cliente eliminado correctamente.'
    template_name = 'biblio_app/cliente/eliminar_cliente.html'

# ------------------------------------------------------------------ Usuario
# Creación de vistas basadas en clase
class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = mod.Usuario.objects.all()
    serializer_class = ser.UsuarioSerializer

class UsuarioListView(ListView):
    model = mod.Usuario
    template_name = 'biblio_app/usuario/listado_usuarios.html'

class UsuarioCreateView(SuccessMessageMixin, CreateView):
    model = mod.Usuario
    form_class = forms.UsuarioForm
    success_url = reverse_lazy('listado_usuarios')
    success_message = 'Usuario creado correctamente.'
    template_name = 'biblio_app/usuario/crear_usuario.html'

class EditarUsuario(SuccessMessageMixin, UpdateView):
    model = mod.Usuario
    form_class = forms.UsuarioForm
    success_url = reverse_lazy('listado_usuarios')
    success_message = 'Usuario modificado correctamente.'
    template_name = 'biblio_app/usuario/crear_usuario.html'

class DetalleUsuario(DetailView):
    model = mod.Usuario
    template_name = 'biblio_app/usuario/detalle_usuario.html'

class EliminarUsuario(EliminarProtegidoMixin, DeleteView):
    model = mod.Usuario
    success_url = reverse_lazy('listado_usuarios')
    mensaje_exito = 'Usuario eliminado correctamente.'
    template_name = 'biblio_app/usuario/eliminar_usuario.html'

# ------------------------------------------------------------------ Categoria
# Creación de vistas basadas en clase
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = mod.Categoria.objects.all()
    serializer_class = ser.CategoriaSerializer

class CategoriaListView(ListView):
    model = mod.Categoria
    template_name = 'biblio_app/categoria/listado_categorias.html'

class CategoriaCreateView(SuccessMessageMixin, CreateView):
    model = mod.Categoria
    form_class = forms.CategoriaForm
    success_url = reverse_lazy('listado_categorias')
    success_message = 'Categoría creado correctamente.'
    template_name = 'biblio_app/categoria/crear_categoria.html'

class EditarCategoria(SuccessMessageMixin, UpdateView):
    model = mod.Categoria
    form_class = forms.CategoriaForm
    success_url = reverse_lazy('listado_categorias')
    success_message = 'Categoría modificado correctamente.'
    template_name = 'biblio_app/categoria/crear_categoria.html'

class DetalleCategoria(DetailView):
    model = mod.Categoria
    template_name = 'biblio_app/categoria/detalle_categoria.html'

class EliminarCategoria(EliminarProtegidoMixin, DeleteView):
    model = mod.Categoria
    success_url = reverse_lazy('listado_categorias')
    mensaje_exito = 'Categoría eliminado correctamente.'
    template_name = 'biblio_app/categoria/eliminar_categoria.html'

# ------------------------------------------------------------------ Bodega
# Creación de vistas basadas en clase
class BodegaViewSet(viewsets.ModelViewSet):
    queryset = mod.Bodega.objects.all()
    serializer_class = ser.BodegaSerializer

class BodegaListView(ListView):
    model = mod.Bodega
    template_name = 'biblio_app/bodega/listado_bodegas.html'

class BodegaCreateView(SuccessMessageMixin, CreateView):
    model = mod.Bodega
    form_class = forms.BodegaForm
    success_url = reverse_lazy('listado_bodegas')
    success_message = 'Bodega creado correctamente.'
    template_name = 'biblio_app/bodega/crear_bodega.html'

class EditarBodega(SuccessMessageMixin, UpdateView):
    model = mod.Bodega
    form_class = forms.BodegaForm
    success_url = reverse_lazy('listado_bodegas')
    success_message = 'Bodega modificado correctamente.'
    template_name = 'biblio_app/bodega/crear_bodega.html'

class DetalleBodega(DetailView):
    model = mod.Bodega
    template_name = 'biblio_app/bodega/detalle_bodega.html'

class EliminarBodega(EliminarProtegidoMixin, DeleteView):
    model = mod.Bodega
    success_url = reverse_lazy('listado_bodegas')
    mensaje_exito = 'Bodega eliminado correctamente.'
    template_name = 'biblio_app/bodega/eliminar_bodega.html'

# ------------------------------------------------------------------ Producto
# Creación de vistas basadas en clase
class ProductoViewSet(viewsets.ModelViewSet):
    queryset = mod.Producto.objects.all()
    serializer_class = ser.ProductoSerializer

class ProductoListView(ListView):
    model = mod.Producto
    template_name = 'biblio_app/producto/listado_productos.html'

class ProductoCreateView(SuccessMessageMixin, CreateView):
    model = mod.Producto
    form_class = forms.ProductoForm
    success_url = reverse_lazy('listado_productos')
    success_message = 'Producto creado correctamente.'
    template_name = 'biblio_app/producto/crear_producto.html'

class EditarProducto(SuccessMessageMixin, UpdateView):
    model = mod.Producto
    form_class = forms.ProductoForm
    success_url = reverse_lazy('listado_productos')
    success_message = 'Producto modificado correctamente.'
    template_name = 'biblio_app/producto/crear_producto.html'

class DetalleProducto(DetailView):
    model = mod.Producto
    template_name = 'biblio_app/producto/detalle_producto.html'

class EliminarProducto(EliminarProtegidoMixin, DeleteView):
    model = mod.Producto
    success_url = reverse_lazy('listado_productos')
    mensaje_exito = 'Producto eliminado correctamente.'
    template_name = 'biblio_app/producto/eliminar_producto.html'

# ------------------------------------------------------------------ Inventario
# Creación de vistas basadas en clase
class InventarioViewSet(viewsets.ModelViewSet):
    queryset = mod.Inventario.objects.all()
    serializer_class = ser.InventarioSerializer

class InventarioListView(ListView):
    model = mod.Inventario
    template_name = 'biblio_app/inventario/listado_inventarios.html'

class InventarioCreateView(SuccessMessageMixin, CreateView):
    model = mod.Inventario
    form_class = forms.InventarioForm
    success_url = reverse_lazy('listado_inventarios')
    success_message = 'Inventario creado correctamente.'
    template_name = 'biblio_app/inventario/crear_inventario.html'

class EditarInventario(SuccessMessageMixin, UpdateView):
    model = mod.Inventario
    form_class = forms.InventarioForm
    success_url = reverse_lazy('listado_inventarios')
    success_message = 'Inventario modificado correctamente.'
    template_name = 'biblio_app/inventario/crear_inventario.html'

class DetalleInventario(DetailView):
    model = mod.Inventario
    template_name = 'biblio_app/inventario/detalle_inventario.html'

class EliminarInventario(EliminarProtegidoMixin, DeleteView):
    model = mod.Inventario
    success_url = reverse_lazy('listado_inventarios')
    mensaje_exito = 'Inventario eliminado correctamente.'
    template_name = 'biblio_app/inventario/eliminar_inventario.html'

# ------------------------------------------------------------------ TipoMovimiento
# Creación de vistas basadas en clase
class TipoMovimientoViewSet(viewsets.ModelViewSet):
    queryset = mod.TipoMovimiento.objects.all()
    serializer_class = ser.TipoMovimientoSerializer

class TipoMovimientoListView(ListView):
    model = mod.TipoMovimiento
    template_name = 'biblio_app/tipo_movimiento/listado_tipos_movimiento.html'

class TipoMovimientoCreateView(SuccessMessageMixin, CreateView):
    model = mod.TipoMovimiento
    form_class = forms.TipoMovimientoForm
    success_url = reverse_lazy('listado_tipos_movimiento')
    success_message = 'Tipo de Movimiento creado correctamente.'
    template_name = 'biblio_app/tipo_movimiento/crear_tipo_movimiento.html'

class EditarTipoMovimiento(SuccessMessageMixin, UpdateView):
    model = mod.TipoMovimiento
    form_class = forms.TipoMovimientoForm
    success_url = reverse_lazy('listado_tipos_movimiento')
    success_message = 'Tipo de Movimiento modificado correctamente.'
    template_name = 'biblio_app/tipo_movimiento/crear_tipo_movimiento.html'

class DetalleTipoMovimiento(DetailView):
    model = mod.TipoMovimiento
    template_name = 'biblio_app/tipo_movimiento/detalle_tipo_movimiento.html'

class EliminarTipoMovimiento(EliminarProtegidoMixin, DeleteView):
    model = mod.TipoMovimiento
    success_url = reverse_lazy('listado_tipos_movimiento')
    mensaje_exito = 'Tipo de Movimiento eliminado correctamente.'
    template_name = 'biblio_app/tipo_movimiento/eliminar_tipo_movimiento.html'

# ------------------------------------------------------------------ MovimientoInventario
# Creación de vistas basadas en clase
class MovimientoInventarioViewSet(viewsets.ModelViewSet):
    queryset = mod.MovimientoInventario.objects.all()
    serializer_class = ser.MovimientoInventarioSerializer

class MovimientoInventarioListView(ListView):
    model = mod.MovimientoInventario
    template_name = 'biblio_app/movimiento/listado_movimientos.html'

class MovimientoInventarioCreateView(SuccessMessageMixin, CreateView):
    model = mod.MovimientoInventario
    form_class = forms.MovimientoInventarioForm
    success_url = reverse_lazy('listado_movimientos')
    success_message = 'Movimiento creado correctamente.'
    template_name = 'biblio_app/movimiento/crear_movimiento.html'

class EditarMovimientoInventario(SuccessMessageMixin, UpdateView):
    model = mod.MovimientoInventario
    form_class = forms.MovimientoInventarioForm
    success_url = reverse_lazy('listado_movimientos')
    success_message = 'Movimiento modificado correctamente.'
    template_name = 'biblio_app/movimiento/crear_movimiento.html'

class DetalleMovimientoInventario(DetailView):
    model = mod.MovimientoInventario
    template_name = 'biblio_app/movimiento/detalle_movimiento.html'

class EliminarMovimientoInventario(EliminarProtegidoMixin, DeleteView):
    model = mod.MovimientoInventario
    success_url = reverse_lazy('listado_movimientos')
    mensaje_exito = 'Movimiento eliminado correctamente.'
    template_name = 'biblio_app/movimiento/eliminar_movimiento.html'

# ------------------------------------------------------------------ Auditoria
# Creación de vistas basadas en clase
class AuditoriaViewSet(viewsets.ModelViewSet):
    queryset = mod.Auditoria.objects.all()
    serializer_class = ser.AuditoriaSerializer

class AuditoriaListView(ListView):
    model = mod.Auditoria
    template_name = 'biblio_app/auditoria/listado_auditorias.html'

class AuditoriaCreateView(SuccessMessageMixin, CreateView):
    model = mod.Auditoria
    form_class = forms.AuditoriaForm
    success_url = reverse_lazy('listado_auditorias')
    success_message = 'Auditoría creado correctamente.'
    template_name = 'biblio_app/auditoria/crear_auditoria.html'

class EditarAuditoria(SuccessMessageMixin, UpdateView):
    model = mod.Auditoria
    form_class = forms.AuditoriaForm
    success_url = reverse_lazy('listado_auditorias')
    success_message = 'Auditoría modificado correctamente.'
    template_name = 'biblio_app/auditoria/crear_auditoria.html'

class DetalleAuditoria(DetailView):
    model = mod.Auditoria
    template_name = 'biblio_app/auditoria/detalle_auditoria.html'

class EliminarAuditoria(EliminarProtegidoMixin, DeleteView):
    model = mod.Auditoria
    success_url = reverse_lazy('listado_auditorias')
    mensaje_exito = 'Auditoría eliminado correctamente.'
    template_name = 'biblio_app/auditoria/eliminar_auditoria.html'
