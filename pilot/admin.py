from django.contrib import admin
from debil.pilot.models import Settings
# Register your models here.

@admin.register(Settings)
class SettingsAdmin