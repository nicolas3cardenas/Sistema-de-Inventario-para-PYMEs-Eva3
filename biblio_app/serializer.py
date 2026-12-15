from rest_framework import serializers

from .models import Proveedor, Cliente, Usuario, Categoria, Bodega
from .models import Producto, Inventario, TipoMovimiento, MovimientoInventario, Auditoria

class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = ('__all__')

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ('__all__')

class UsuarioSerializer(serializers.ModelSerializer):
    # La contraseña solo se escribe (nunca se entrega en las respuestas) y se guarda encriptada
    password = serializers.CharField(write_only=True,required=False,style={'input_type':'password'})

    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'password',
            'first_name',
            'last_name',
            'email',
            'rut',
            'telefono',
            'proveedor',
            'groups',
            'is_active',
            'date_joined',
            'created_at',
            'updated_at']
        read_only_fields = ['date_joined','created_at','updated_at']

    def create(self,validated_data):
        password = validated_data.pop('password',None)
        grupos = validated_data.pop('groups',[])
        usuario = Usuario(**validated_data)
        if password:
            usuario.set_password(password)
        else:
            usuario.set_unusable_password()
        usuario.save()
        usuario.groups.set(grupos)
        return usuario

    def update(self,instance,validated_data):
        password = validated_data.pop('password',None)
        usuario = super().update(instance,validated_data)
        if password:
            usuario.set_password(password)
            usuario.save()
        return usuario

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ('__all__')

class BodegaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bodega
        fields = ('__all__')

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ('__all__')

class InventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventario
        fields = ('__all__')

class TipoMovimientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoMovimiento
        fields = ('__all__')

class MovimientoInventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimientoInventario
        fields = ('__all__')

class AuditoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Auditoria
        fields = ('__all__')
