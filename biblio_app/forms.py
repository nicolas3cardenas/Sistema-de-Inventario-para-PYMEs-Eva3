from django import forms
from django.db.models import Q
from django.contrib.auth import password_validation
from django.contrib.auth.models import Group, Permission
from . import models as mod

# Atributos HTML reutilizados en los widgets (clases de Bootstrap)
clase_control = 'form-control'
clase_select = 'form-select'
clase_check = 'form-check-input'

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
    # La contraseña no es un campo del modelo que se guarde tal cual: se encripta con set_password()
    password = forms.CharField(
        label='Contraseña',
        required=False,
        widget=forms.PasswordInput(
            attrs={
                'class':clase_control,
                'placeholder':'Contraseña...'
            }
        )
    )
    # Los perfiles de acceso son los Grupos de Django
    groups = forms.ModelMultipleChoiceField(
        label='Grupos',
        queryset=Group.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class':clase_check})
    )

    class Meta:
        model = mod.Usuario
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'rut',
            'telefono',
            'proveedor',
            'groups',
            'is_active']
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre de usuario...',
                    'type':'text'
                }
            ),
            'first_name': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombres...',
                    'type':'text'
                }
            ),
            'last_name': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Apellidos...',
                    'type':'text'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'correo@empresa.cl'
                }
            ),
            'rut': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'12.345.678-9',
                    'type':'text'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'+56 9 1234 5678',
                    'type':'tel'
                }
            ),
            'proveedor': forms.Select(
                attrs={'class':clase_select}
            ),
            'is_active': forms.CheckboxInput(
                attrs={'class':clase_check}
            )
        }
        labels = {
            'username': 'Nombre de usuario',
            'first_name': 'Nombres',
            'last_name': 'Apellidos',
            'email': 'Correo',
            'is_active': 'Activo'
        }

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        # Al crear, la contraseña es obligatoria. Al editar, dejarla en blanco mantiene la actual.
        self.fields['password'].required = not self.instance.pk
        if self.instance.pk:
            self.fields['password'].widget.attrs['placeholder'] = 'Dejar en blanco para mantener la actual'

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            # Aplica las reglas de AUTH_PASSWORD_VALIDATORS definidas en settings.py
            password_validation.validate_password(password,self.instance)
        return password

    def save(self,commit=True):
        usuario = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            usuario.set_password(password)
        if commit:
            usuario.save()
            self.save_m2m()
        return usuario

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

class FormularioGrupo(forms.ModelForm):
    # Solo se ofrecen los permisos de la aplicación y los de gestión de grupos
    permissions = forms.ModelMultipleChoiceField(
        label='Permisos',
        queryset=Permission.objects.filter(
            Q(content_type__app_label='biblio_app') |
            Q(content_type__app_label='auth',content_type__model='group')
        ).select_related('content_type').order_by('content_type__app_label','codename'),
        widget=forms.CheckboxSelectMultiple(attrs={'class':clase_check}),
        required=False
    )
    # Los usuarios se relacionan con el grupo por la relación inversa user_set,
    # por eso se agregan como un campo propio del formulario
    usuarios = forms.ModelMultipleChoiceField(
        label='Usuarios',
        queryset=mod.Usuario.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class':clase_check})
    )

    class Meta:
        model = Group
        fields = ['name','permissions']
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class':clase_control,
                    'placeholder':'Nombre del grupo...',
                    'type':'text'
                }
            )
        }
        labels = {'name': 'Nombre del grupo'}

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        if self.instance.pk:
            self.fields['usuarios'].initial = self.instance.user_set.all()

    def save(self,commit=True):
        grupo = super().save(commit=commit)
        if commit:
            grupo.user_set.set(self.cleaned_data['usuarios'])
        return grupo
