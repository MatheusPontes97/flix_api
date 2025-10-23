from django.contrib import admin
from actors.models import Actor

@admin.register(Actor)
class Actors(admin.ModelAdmin):
    list_display = ('id', 'name', 'birthday', 'nationality')
    search_fields = ('name',)


