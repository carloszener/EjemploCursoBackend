from django.contrib.auth.models import AbstractUser
from django.db import models
class Usuario(AbstractUser):
    ciudad = models.CharField(max_length=100)
    rol = models.CharField(max_length=20, choices=[
        ('administrador', 'Administrador'),
        ('bibliotecario', 'Bibliotecario'),
    ], default='bibliotecario')