from django.db import models
from django.contrib.auth.models import AbstractUser

str_habilitado = "Habilitado"
str_fecha_creacion = "Fecha Creación"
str_fecha_actualizacion = "Fecha Actualización"
str_nombre = "Nombre"
str_descripcion = "Descripción"
str_email = "Email"
str_telefono = "Teléfono"
str_direccion = "Dirección"

class Proveedor(models.Model):
    nombre = models.CharField(str_nombre,max_length=100,null=False)
    razon_social = models.CharField("Razón Social",max_length=150,null=True,blank=True)
    rut = models.CharField("RUT",max_length=12,null=False)
    correo = models.EmailField(str_email,null=True,blank=True)
    telefono = models.CharField(str_telefono,max_length=15,null=True,blank=True)
    direccion = models.CharField(str_direccion,max_length=150,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table_comment = "Proveedores que abastecen de productos a la PYME."
        verbose_name = 'proveedor'
        verbose_name_plural = 'proveedores'

class Cliente(models.Model):
    nombre = models.CharField(str_nombre,max_length=100,null=False)
    rut = models.CharField("RUT",max_length=12,null=True,blank=True)
    correo = models.EmailField(str_email,null=True,blank=True)
    telefono = models.CharField(str_telefono,max_length=15,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table_comment = "Clientes a quienes se les realizan salidas (ventas) de productos."
        verbose_name = 'cliente'
        verbose_name_plural = 'clientes'

# Usuario extiende AbstractUser: es el usuario que inicia sesión en el sistema.
# Los perfiles de acceso (antes el modelo Rol) ahora son los Grupos de Django.
class Usuario(AbstractUser):
    rut = models.CharField("RUT",max_length=12,null=True,blank=True)
    telefono = models.CharField(str_telefono,max_length=15,null=True,blank=True)
    proveedor = models.ForeignKey(Proveedor,on_delete=models.PROTECT,null=True,blank=True)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)

    REQUIRED_FIELDS = ['first_name','last_name','rut','email']

    def __str__(self):
        return f"{self.username} - {self.get_full_name()}"

    class Meta:
        db_table_comment = "Usuarios del sistema (administradores y proveedores) que inician sesión."
        verbose_name = 'usuario'
        verbose_name_plural = 'usuarios'

class Categoria(models.Model):
    nombre = models.CharField(str_nombre,max_length=50,null=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table_comment = "Categorías para clasificar los productos."
        verbose_name = 'categoría'
        verbose_name_plural = 'categorías'

class Bodega(models.Model):
    nombre = models.CharField(str_nombre,max_length=50,null=False)
    direccion = models.CharField(str_direccion,max_length=150,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table_comment = "Bodegas o sucursales donde se almacena el stock de productos."
        verbose_name = 'bodega'
        verbose_name_plural = 'bodegas'

class Producto(models.Model):
    sku = models.CharField("SKU",max_length=30,null=False)
    nombre = models.CharField(str_nombre,max_length=100,null=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    precio = models.DecimalField("Precio",max_digits=10,decimal_places=2,null=False)
    stock_minimo = models.IntegerField("Stock Mínimo",default=0,null=False)
    fecha_vencimiento = models.DateField("Fecha Vencimiento",null=True,blank=True)
    es_publico = models.BooleanField("Información Pública",default=True,null=False)
    categoria = models.ForeignKey(Categoria,on_delete=models.PROTECT,null=False,blank=False)
    proveedor = models.ForeignKey(Proveedor,on_delete=models.PROTECT,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    def __str__(self):
        return f"{self.sku} - {self.nombre}"
    class Meta:
        db_table_comment = "Productos gestionados por la PYME."
        verbose_name = 'producto'
        verbose_name_plural = 'productos'

class Inventario(models.Model):
    producto = models.ForeignKey(Producto,on_delete=models.PROTECT,null=False,blank=False)
    bodega = models.ForeignKey(Bodega,on_delete=models.PROTECT,null=False,blank=False)
    cantidad = models.IntegerField("Cantidad",default=0,null=False)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)
    def __str__(self):
        return f"{self.producto} en {self.bodega}"
    class Meta:
        db_table_comment = "Stock actual de un producto en una bodega específica."
        verbose_name = 'inventario'
        verbose_name_plural = 'inventarios'

class TipoMovimiento(models.Model):
    nombre = models.CharField(str_nombre,max_length=30,null=False)
    descripcion = models.CharField(str_descripcion,max_length=255,null=True,blank=True)
    habilitado = models.BooleanField(str_habilitado,default=True,null=False)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table_comment = "Tipos de movimiento de inventario (Entrada, Salida, Ajuste, Devolución)."
        verbose_name = 'tipo de movimiento'
        verbose_name_plural = 'tipos de movimiento'

class MovimientoInventario(models.Model):
    producto = models.ForeignKey(Producto,on_delete=models.PROTECT,null=False,blank=False)
    bodega = models.ForeignKey(Bodega,on_delete=models.PROTECT,null=False,blank=False)
    tipo_movimiento = models.ForeignKey(TipoMovimiento,on_delete=models.PROTECT,null=False,blank=False)
    usuario = models.ForeignKey(Usuario,on_delete=models.PROTECT,null=False,blank=False)
    proveedor = models.ForeignKey(Proveedor,on_delete=models.PROTECT,null=True,blank=True)
    cliente = models.ForeignKey(Cliente,on_delete=models.PROTECT,null=True,blank=True)
    cantidad = models.IntegerField("Cantidad",null=False)
    observacion = models.CharField("Observación",max_length=255,null=True,blank=True)
    fecha_movimiento = models.DateTimeField("Fecha Movimiento",auto_now_add=True)
    def __str__(self):
        return f"{self.tipo_movimiento}: {self.cantidad} x {self.producto}"
    class Meta:
        db_table_comment = "Histórico de entradas, salidas y ajustes de stock, asociados a un proveedor o cliente según corresponda."
        verbose_name = 'movimiento de inventario'
        verbose_name_plural = 'movimientos de inventario'

class Auditoria(models.Model):
    usuario = models.ForeignKey(Usuario,on_delete=models.PROTECT,null=True,blank=True)
    entidad = models.CharField("Entidad Afectada",max_length=50,null=False)
    accion = models.CharField("Acción",max_length=30,null=False)
    detalle = models.CharField("Detalle",max_length=255,null=True,blank=True)
    fecha_evento = models.DateTimeField("Fecha Evento",auto_now_add=True)
    def __str__(self):
        return f"{self.accion} - {self.entidad}"
    class Meta:
        db_table_comment = "Registro de auditoría de acciones relevantes realizadas en el sistema."
        verbose_name = 'auditoría'
        verbose_name_plural = 'auditorías'
