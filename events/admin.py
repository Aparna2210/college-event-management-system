from django.contrib import admin
from .models import Event, Registration


class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'venue')


class RegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'event',
        'department',
        'semester',
        'is_winner',
        'position'
    )

    list_filter = ('event', 'is_winner', 'position')

    search_fields = ('name', 'email', 'team_name')

    list_editable = ('is_winner', 'position')


admin.site.register(Event, EventAdmin)
admin.site.register(Registration, RegistrationAdmin)