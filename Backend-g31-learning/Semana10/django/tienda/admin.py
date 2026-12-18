from django.contrib import admin
from .models import ProductosModel

# Register your models here.
# RETO 02
# Registrar el modelo de productos en el admin

@admin.register(ProductosModel)
class ProductosAdmin(admin.ModelAdmin):
    list_display = ["nombre", "precio", "stock", "categoria"]
    search_fields = ["nombre"]