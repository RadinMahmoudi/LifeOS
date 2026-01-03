from django.contrib import admin
from .models import Goal, WeeklyChallenge


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'goal_type', 'is_completed', 'target_date', 'created_at')
    list_filter = ('goal_type', 'is_completed', 'target_date', 'user')
    search_fields = ('title', 'description')
    date_hierarchy = 'created_at'


@admin.register(WeeklyChallenge)
class WeeklyChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'is_completed', 'week_start', 'week_end', 'points')
    list_filter = ('is_completed', 'week_start', 'user')
    search_fields = ('title', 'description')
    date_hierarchy = 'week_start'

