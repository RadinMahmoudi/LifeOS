from django.contrib import admin
from .models import Note, NoteCategory


@admin.register(NoteCategory)
class NoteCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'color')
    list_filter = ('user',)
    search_fields = ('name',)


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'category', 'is_markdown', 'created_at', 'updated_at')
    list_filter = ('category', 'is_markdown', 'created_at')
    search_fields = ('title', 'content')
    date_hierarchy = 'created_at'

