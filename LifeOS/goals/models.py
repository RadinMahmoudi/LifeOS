"""
Goals and challenges models.
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from datetime import timedelta


class Goal(models.Model):
    """
    Short-term and long-term goals with progress tracking.
    """
    GOAL_TYPE_CHOICES = [
        ('short', 'کوتاه مدت'),
        ('long', 'بلند مدت'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='goals', verbose_name='کاربر')
    title = models.CharField(max_length=200, verbose_name='عنوان')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    goal_type = models.CharField(max_length=10, choices=GOAL_TYPE_CHOICES, default='short', verbose_name='نوع هدف')
    
    target_value = models.PositiveIntegerField(blank=True, null=True, verbose_name='مقدار هدف')
    current_value = models.PositiveIntegerField(default=0, verbose_name='مقدار فعلی')
    
    start_date = models.DateField(default=timezone.now, verbose_name='تاریخ شروع')
    target_date = models.DateField(verbose_name='تاریخ هدف')
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name='تاریخ تکمیل')
    
    is_completed = models.BooleanField(default=False, verbose_name='تکمیل شده')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')
    
    class Meta:
        verbose_name = 'هدف'
        verbose_name_plural = 'اهداف'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_progress_percentage(self):
        """Calculate progress percentage."""
        if self.target_value and self.target_value > 0:
            progress = min((self.current_value / self.target_value) * 100, 100)
            return round(progress, 1)
        return 0
    
    def is_overdue(self):
        """Check if goal is overdue."""
        if not self.is_completed and timezone.now().date() > self.target_date:
            return True
        return False
    
    def days_remaining(self):
        """Calculate days remaining until target date."""
        today = timezone.now().date()
        if today <= self.target_date:
            return (self.target_date - today).days
        return 0


class WeeklyChallenge(models.Model):
    """
    Weekly challenges for gamification.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='weekly_challenges', verbose_name='کاربر')
    title = models.CharField(max_length=200, verbose_name='عنوان')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    
    week_start = models.DateField(verbose_name='شروع هفته')
    week_end = models.DateField(verbose_name='پایان هفته')
    
    target_value = models.PositiveIntegerField(verbose_name='مقدار هدف')
    current_value = models.PositiveIntegerField(default=0, verbose_name='مقدار فعلی')
    
    is_completed = models.BooleanField(default=False, verbose_name='تکمیل شده')
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name='تاریخ تکمیل')
    
    points = models.PositiveIntegerField(default=10, verbose_name='امتیاز')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')
    
    class Meta:
        verbose_name = 'چالش هفتگی'
        verbose_name_plural = 'چالش‌های هفتگی'
        ordering = ['-week_start']
    
    def __str__(self):
        return f'{self.title} - {self.week_start}'
    
    def get_progress_percentage(self):
        """Calculate progress percentage."""
        if self.target_value > 0:
            progress = min((self.current_value / self.target_value) * 100, 100)
            return round(progress, 1)
        return 0

