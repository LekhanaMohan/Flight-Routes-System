from django.contrib import admin
from .models import Airport, Route

@admin.register(Airport)
class AirportAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'name')
    search_fields = ('code', 'name')


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('id', 'origin', 'destination', 'position', 'duration')
    list_filter = ('position',)
    search_fields = ('origin__code', 'destination__code')
