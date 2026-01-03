from django.contrib import admin
from .models import Quote, PersonalMessage


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('text', 'author', 'quote_type', 'is_favorite', 'user', 'created_at')
    list_filter = ('quote_type', 'is_favorite', 'is_personal_message', 'created_at')
    search_fields = ('text', 'author')
    date_hierarchy = 'created_at'


@admin.register(PersonalMessage)
class PersonalMessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'is_active', 'created_at')
    list_filter = ('is_active', 'date', 'user')
    search_fields = ('message',)
    date_hierarchy = 'date'

