from django.contrib import admin
from .models import Device

# Register your models here.
@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("username", "hostname", "ip", "serial", "location", "last_seen")
    search_fields = ("username", "hostname", "ip", "serial")
    list_filter = ("location",)