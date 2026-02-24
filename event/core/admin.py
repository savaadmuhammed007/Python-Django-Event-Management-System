from django.contrib import admin
from . import models

# Register your models here.

class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "event_date", "location", "created_at")
    list_filter = ("event_date", "location")
    search_fields = ("title", "location")


admin.site.register(models.Event, EventAdmin)