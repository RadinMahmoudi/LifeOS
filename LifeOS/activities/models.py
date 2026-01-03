"""
Activity tracking models.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class ActivityType(models.Model):
    """
    Predefined activity types (sports, work, study, life, etc.)
    """
    name = models.CharField(max_length=100, verbose_name='نام')
    name_en = models.CharField(max_length=100, blank=True, verbose_name='نام انگلیسی')
    icon = models.CharField(max_length=50, blank=True, verbose_name='آیکون')
    color = models.CharField(max_length=20, default='#3b82f6', verbose_name='رنگ')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_types', verbose_name='کاربر')
    
    class Meta:
        verbose_name = 'نوع فعالیت'
        verbose_name_plural = 'انواع فعالیت'
        unique_together = ('user', 'name')
    
    def __str__(self):
        return self.name


class Activity(models.Model):
    """
    User activity tracking model.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities', verbose_name='کاربر')
    activity_type = models.ForeignKey(ActivityType, on_delete=models.CASCADE, related_name='activities', verbose_name='نوع فعالیت')
    
    title = models.CharField(max_length=200, verbose_name='عنوان')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    duration_minutes = models.PositiveIntegerField(verbose_name='مدت زمان (دقیقه)')
    date = models.DateField(default=timezone.now, verbose_name='تاریخ')
    notes = models.TextField(blank=True, verbose_name='یادداشت‌ها')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')
    
    class Meta:
        verbose_name = 'فعالیت'
        verbose_name_plural = 'فعالیت‌ها'
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f'{self.title} - {self.date}'
    
    def get_duration_hours(self):
        """Convert duration to hours with decimal."""
        return round(self.duration_minutes / 60, 2)

