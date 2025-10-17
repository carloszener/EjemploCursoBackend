from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario
class UsuarioAdmin(UserAdmin):
    list_display = (
        'username', 'email', 'ciudad',
        'rol', 'is_staff'
    )
    list_filter = ('rol', 'is_staff', 'is_superuser')
   
    fieldsets = UserAdmin.fieldsets + (
        ('Información adicional', {
            'fields': ('ciudad', 'rol')
        }),
    )
admin.site.register(Usuario, UsuarioAdmin)
