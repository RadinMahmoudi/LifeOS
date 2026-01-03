from django.contrib import admin
from .models import ActivityType, Activity


@admin.register(ActivityType)
class ActivityTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'icon', 'color')
    list_filter = ('user',)
    search_fields = ('name', 'name_en')


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'activity_type', 'duration_minutes', 'date', 'created_at')
    list_filter = ('date', 'activity_type', 'user')
    search_fields = ('title', 'description')
    date_hierarchy = 'date'

