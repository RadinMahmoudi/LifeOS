from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'first_name_fa', 'last_name_fa', 'dark_mode', 'created_at')
    list_filter = ('dark_mode', 'created_at')
    search_fields = ('user__username', 'first_name_fa', 'last_name_fa')

