from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    Proveedor, Cliente, Usuario, Categoria, Bodega,
    Producto, Inventario, TipoMovimiento, MovimientoInventario, Auditoria
)

# Register your models here.
# UserAdmin permite administrar usuarios, sus grupos y permisos desde /admin/.
# Se agregan los campos propios de Usuario a los formularios del administrador.
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Datos adicionales', {'fields': ('rut','telefono','proveedor')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Datos adicionales', {'fields': ('rut','telefono','proveedor')}),
    )

admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Proveedor)
admin.site.register(Cliente)
admin.site.register(Categoria)
admin.site.register(Bodega)
admin.site.register(Producto)
admin.site.register(Inventario)
admin.site.register(TipoMovimiento)
admin.site.register(MovimientoInventario)
admin.site.register(Auditoria)
