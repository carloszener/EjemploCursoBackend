from django.db import models
from django.utils import timezone
from usuarios.models import Usuario
from libros.models import Libro

class Prestamo(models.Model):
    id_usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name="prestamos",
        db_column = 'id_usuario'
    )
    id_libro = models.ForeignKey(
        Libro,
        on_delete = models.CASCADE,
        related_name = "prestamos",
        db_column = 'id_libro'
    )
    fecha_prestamo = models.DateField(default = timezone.localdate())
    fecha_devolucion = models.DateField(null = True, blank = True)