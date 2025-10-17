from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
class Libro(models.Model):
    titulo = models.CharField(max_length = 150)
    autor = models.CharField(max_length = 200)
    anio_publicacion = models.IntegerField(validators=[MinValueValidator(1000), MaxValueValidator(2025)])
    def __str__(self):
        return f"{self.titulo} ({self.autor})"
