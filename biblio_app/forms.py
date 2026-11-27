from django import forms
from . import models as mod

# Atributos HTML reutilizados en los widgets (clases de Bootstrap)
clase_control = 'form-control'
clase_select = 'form-select'
clase_check = 'form-check-input'

class RolForm(forms.ModelForm):
    class Meta:
        model = mod.Rol
        fields = [
            'nombre',
            'descripcion',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre del rol...',
                    'type':'text'
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class':clase_control,
                    'placeholder':'Descripción del rol...',
                    'rows':'3'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = mod.Proveedor
        fields = [
            'nombre',
            'razon_social',
            'rut',
            'correo',
            'telefono',
            'direccion',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre del proveedor...',
                    'type':'text'
                }
            ),
            'razon_social': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Razón social...',
                    'type':'text'
                }
            ),
            'rut': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'12.345.678-9',
                    'type':'text'
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'correo@proveedor.cl'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'+56 9 1234 5678',
                    'type':'tel'
                }
            ),
            'direccion': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Dirección del proveedor...',
                    'type':'text'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class ClienteForm(forms.ModelForm):
    class Meta:
        model = mod.Cliente
        fields = [
            'nombre',
            'rut',
            'correo',
            'telefono',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre del cliente...',
                    'type':'text'
                }
            ),
            'rut': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'12.345.678-9',
                    'type':'text'
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'correo@cliente.cl'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'+56 9 1234 5678',
                    'type':'tel'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = mod.Usuario
        fields = [
            'nombre',
            'rut',
            'correo',
            'telefono',
            'contrasenia',
            'rol',
            'proveedor',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre completo...',
                    'type':'text'
                }
            ),
            'rut': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'12.345.678-9',
                    'type':'text'
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'correo@empresa.cl'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'+56 9 1234 5678',
                    'type':'tel'
                }
            ),
            'contrasenia': forms.PasswordInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Contraseña...'
                }
            ),
            'rol': forms.Select(
                attrs={'class':clase_select}
            ),
            'proveedor': forms.Select(
                attrs={'class':clase_select}
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        # Al crear, la contraseña es obligatoria. Al editar, dejarla en blanco mantiene la actual.
        self.fields['contrasenia'].required = not self.instance.pk
        if self.instance.pk:
            self.fields['contrasenia'].widget.attrs['placeholder'] = 'Dejar en blanco para mantener la actual'

    def clean_contrasenia(self):
        contrasenia = self.cleaned_data.get('contrasenia')
        if not contrasenia and self.instance.pk:
            return self.instance.contrasenia
        return contrasenia

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = mod.Categoria
        fields = [
            'nombre',
            'descripcion',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre de la categoría...',
                    'type':'text'
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class':clase_control,
                    'placeholder':'Descripción de la categoría...',
                    'rows':'3'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class BodegaForm(forms.ModelForm):
    class Meta:
        model = mod.Bodega
        fields = [
            'nombre',
            'direccion',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre de la bodega...',
                    'type':'text'
                }
            ),
            'direccion': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Dirección de la bodega...',
                    'type':'text'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class ProductoForm(forms.ModelForm):
    class Meta:
        model = mod.Producto
        fields = [
            'sku',
            'nombre',
            'descripcion',
            'precio',
            'stock_minimo',
            'fecha_vencimiento',
            'categoria',
            'proveedor',
            'es_publico',
            'habilitado']
        widgets = {
            'sku': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Código SKU...',
                    'type':'text'
                }
            ),
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre del producto...',
                    'type':'text'
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class':clase_control,
                    'placeholder':'Descripción del producto...',
                    'rows':'3'
                }
            ),
            'precio': forms.NumberInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'0.00',
                    'min':'0',
                    'step':'0.01'
                }
            ),
            'stock_minimo': forms.NumberInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'0',
                    'min':'0'
                }
            ),
            # El input type="date" del navegador exige el valor en formato AAAA-MM-DD
            # (el navegador lo muestra como día/mes/año según el idioma del equipo).
            'fecha_vencimiento': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class':clase_control,
                    'type':'date'
                }
            ),
            'categoria': forms.Select(
                attrs={'class':clase_select}
            ),
            'proveedor': forms.Select(
                attrs={'class':clase_select}
            ),
            'es_publico': forms.CheckboxInput(
                attrs={'class':clase_check}
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class InventarioForm(forms.ModelForm):
    class Meta:
        model = mod.Inventario
        fields = [
            'producto',
            'bodega',
            'cantidad',
            'habilitado']
        widgets = {
            'producto': forms.Select(
                attrs={'class':clase_select}
            ),
            'bodega': forms.Select(
                attrs={'class':clase_select}
            ),
            'cantidad': forms.NumberInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'0',
                    'min':'0'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class TipoMovimientoForm(forms.ModelForm):
    class Meta:
        model = mod.TipoMovimiento
        fields = [
            'nombre',
            'descripcion',
            'habilitado']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Entrada, Salida, Ajuste...',
                    'type':'text'
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class':clase_control,
                    'placeholder':'Descripción del tipo de movimiento...',
                    'rows':'3'
                }
            ),
            'habilitado': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }

class MovimientoInventarioForm(forms.ModelForm):
    class Meta:
        model = mod.MovimientoInventario
        fields = [
            'producto',
            'bodega',
            'tipo_movimiento',
            'usuario',
            'proveedor',
            'cliente',
            'cantidad',
            'observacion']
        widgets = {
            'producto': forms.Select(
                attrs={'class':clase_select}
            ),
            'bodega': forms.Select(
                attrs={'class':clase_select}
            ),
            'tipo_movimiento': forms.Select(
                attrs={'class':clase_select}
            ),
            'usuario': forms.Select(
                attrs={'class':clase_select}
            ),
            'proveedor': forms.Select(
                attrs={'class':clase_select}
            ),
            'cliente': forms.Select(
                attrs={'class':clase_select}
            ),
            'cantidad': forms.NumberInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Cantidad...'
                }
            ),
            'observacion': forms.Textarea(
                attrs={
                    'class':clase_control,
                    'placeholder':'Observaciones del movimiento...',
                    'rows':'3'
                }
            )
        }

class AuditoriaForm(forms.ModelForm):
    class Meta:
        model = mod.Auditoria
        fields = [
            'usuario',
            'entidad',
            'accion',
            'detalle']
        widgets = {
            'usuario': forms.Select(
                attrs={'class':clase_select}
            ),
            'entidad': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Entidad afectada...',
                    'type':'text'
                }
            ),
            'accion': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Crear, Modificar, Eliminar...',
                    'type':'text'
                }
            ),
            'detalle': forms.Textarea(
                attrs={
                    'class':clase_control,
                    'placeholder':'Detalle del evento...',
                    'rows':'3'
                }
            )
        }
