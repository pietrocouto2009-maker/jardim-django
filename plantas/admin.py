from django.contrib import admin

from .models import Planta


@admin.register(Planta)
class PlantaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'rega_dias', 'regas')
    list_filter = ('categoria',)
    search_fields = ('nome',)
