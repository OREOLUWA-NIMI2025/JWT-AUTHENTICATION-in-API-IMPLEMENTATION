from django.contrib import admin
from .models import Task
# Register your models here.
from django.contrib import admin

class TaskAdmin(admin.ModelAdmin):
    list_display = ["title","description"]
    # prepopulated_fields = {"slug": ("title"),}
    search_fields = ["title", "description"]



admin.site.register(Task, TaskAdmin)