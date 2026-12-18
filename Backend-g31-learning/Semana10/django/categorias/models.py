from django.db import models

# Create your models here.
class CategoriasModel(models.Model):
    # String(255) => CharField
    # Text        => TextField
    # Boolean     => BooleanField
    # DateTime    => DateTimeField
    # Enteros     => IntegerField
    # El id se crea automaticamente
    # Se solicita crear la tabla categorias
    # la cual debe contar con el nombre, descripcion, activo y fecha_creacion.
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField()
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "categorias"
        verbose_name_plural = "Categorias"

    # El método str, define como se va a ver una clase en el admin

    def __str__(self):
        return self.nombre