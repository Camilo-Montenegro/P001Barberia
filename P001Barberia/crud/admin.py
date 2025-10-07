from django.contrib import admin

from .models import cliente,turnos

@admin.register(cliente)
class clienteAdmin(admin.ModelAdmin):
    ordering = ('-cedula',)

@admin.register(turnos)
class turnosAdmin(admin.ModelAdmin):
    ordering = ('-turno',)

