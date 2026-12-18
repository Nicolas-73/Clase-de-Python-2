from django.db import models
from categorias.models import CategoriasModel

# Create your models here.
# RETO 01
# Se solicita crear un modelo llamado ProductosModel
# que cotenga los sig. campos:
#  nombre, descripcion, precio, stock, fecha_creacion, fecha_actualizacion

class ProductosModel(models.Model):
    nombre = models.CharField(max_length=100, null=False)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=5, decimal_places=2, null=False)
    stock = models.IntegerField(null=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_created=True)
    categorias = models.ForeignKey(CategoriasModel, 
                                   on_delete=models.PROTECT, 
                                   null=True, 
                                   blank=True)

    # models.CASCADE
    # models.RESTRICT
    # models.SET_NULL

    class Meta:
        db_table = "productos"
        verbose_name_plural = "Productos"

# Se solicita crear un modelo llamado TiendasModel
# que cotenga los sig. campos:
#  nombre, descripcion, telefono, email, fecha_creacion, fecha_actualizacion

class TiendasModel(models.Model):
    nombre = models.CharField(max_length=150, null=False)
    descripcion = models.TextField(max_length=200)
    telefono = models.CharField(max_length=9)
    email = models.CharField(unique=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_created=True)

    class Meta:
        db_table = "tiendas"