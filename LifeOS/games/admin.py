from django.contrib import admin
from .models import GameScore, DailyChallenge


@admin.register(GameScore)
class GameScoreAdmin(admin.ModelAdmin):
    list_display = ('user', 'game_type', 'score', 'level', 'date', 'played_at')
    list_filter = ('game_type', 'date', 'user')
    search_fields = ('user__username',)
    date_hierarchy = 'date'


@admin.register(DailyChallenge)
class DailyChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'date', 'is_completed', 'points', 'created_at')
    list_filter = ('is_completed', 'date', 'user')
    search_fields = ('title', 'description')
    date_hierarchy = 'date'

