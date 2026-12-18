from django.contrib import admin
from .models import CategoriasModel

# Aquí se registran los modelos
# que deseas que se vean dentro del panel del admi

# Método 01:
# admin.site.register(CategoriasModel)

# Método 02:
@admin.register(CategoriasModel)
class CategoriasAdmin(admin.ModelAdmin):
    list_display = ["id", "nombre", "descripcion"]
    search_fields = ["nombre"]