from django.contrib import admin
from .models import Prestamo, Libro
@admin.register(Prestamo)
class PrestamoAdmin(admin.ModelAdmin):
    list_display = ('id', 'id_usuario', 'id_libro', 'fecha_prestamo', 'fecha_devolucion')
    search_fields = (
        'id_usuario__nombre',   
        'id_usuario__correo',   
        'id_libro__titulo',              
    )
    list_filter = ('fecha_prestamo',)




@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'autor', 'anio_publicacion')
    list_filter = ('anio_publicacion',)
    search_fields = ('titulo', 'autor')