from rest_framework import viewsets

from . import models as mod
from . import serializer as ser

# Un ModelViewSet entrega automáticamente el CRUD completo (GET, POST, PUT, PATCH, DELETE).
# La autenticación (sesión) y los permisos por modelo se configuran en REST_FRAMEWORK (settings.py).

class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = mod.Proveedor.objects.all()
    serializer_class = ser.ProveedorSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = mod.Cliente.objects.all()
    serializer_class = ser.ClienteSerializer

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = mod.Usuario.objects.all()
    serializer_class = ser.UsuarioSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = mod.Categoria.objects.all()
    serializer_class = ser.CategoriaSerializer

class BodegaViewSet(viewsets.ModelViewSet):
    queryset = mod.Bodega.objects.all()
    serializer_class = ser.BodegaSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = mod.Producto.objects.all()
    serializer_class = ser.ProductoSerializer

class InventarioViewSet(viewsets.ModelViewSet):
    queryset = mod.Inventario.objects.all()
    serializer_class = ser.InventarioSerializer

class TipoMovimientoViewSet(viewsets.ModelViewSet):
    queryset = mod.TipoMovimiento.objects.all()
    serializer_class = ser.TipoMovimientoSerializer

class MovimientoInventarioViewSet(viewsets.ModelViewSet):
    queryset = mod.MovimientoInventario.objects.all()
    serializer_class = ser.MovimientoInventarioSerializer

class AuditoriaViewSet(viewsets.ModelViewSet):
    queryset = mod.Auditoria.objects.all()
    serializer_class = ser.AuditoriaSerializer
