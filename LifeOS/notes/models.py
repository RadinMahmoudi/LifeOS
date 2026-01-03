"""
Notes system models.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class NoteCategory(models.Model):
    """
    Categories for notes (personal, work, ideas, etc.)
    """
    name = models.CharField(max_length=100, verbose_name='نام')
    color = models.CharField(max_length=20, default='#3b82f6', verbose_name='رنگ')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='note_categories', verbose_name='کاربر')
    
    class Meta:
        verbose_name = 'دسته‌بندی یادداشت'
        verbose_name_plural = 'دسته‌بندی‌های یادداشت'
        unique_together = ('user', 'name')
    
    def __str__(self):
        return self.name


class Note(models.Model):
    """
    Note model with markdown support.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes', verbose_name='کاربر')
    category = models.ForeignKey(NoteCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='notes', verbose_name='دسته‌بندی')
    
    title = models.CharField(max_length=200, verbose_name='عنوان')
    content = models.TextField(verbose_name='محتوا')
    is_markdown = models.BooleanField(default=False, verbose_name='استفاده از Markdown')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')
    
    class Meta:
        verbose_name = 'یادداشت'
        verbose_name_plural = 'یادداشت‌ها'
        ordering = ['-updated_at', '-created_at']
    
    def __str__(self):
        return self.title

