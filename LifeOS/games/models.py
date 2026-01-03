"""
Mini games and daily challenges models.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class GameScore(models.Model):
    """
    Track user scores for mini games.
    """
    GAME_TYPES = [
        ('memory', 'حافظه'),
        ('math', 'ریاضی'),
        ('word', 'کلمه'),
        ('puzzle', 'پازل'),
        ('focus', 'تمرکز'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='game_scores', verbose_name='کاربر')
    game_type = models.CharField(max_length=20, choices=GAME_TYPES, verbose_name='نوع بازی')
    score = models.PositiveIntegerField(verbose_name='امتیاز')
    level = models.PositiveIntegerField(default=1, verbose_name='سطح')
    
    # Timestamps
    played_at = models.DateTimeField(auto_now_add=True, verbose_name='زمان بازی')
    date = models.DateField(default=timezone.now, verbose_name='تاریخ')
    
    class Meta:
        verbose_name = 'امتیاز بازی'
        verbose_name_plural = 'امتیازهای بازی'
        ordering = ['-score', '-played_at']
    
    def __str__(self):
        return f'{self.user.username} - {self.get_game_type_display()} - {self.score}'


class DailyChallenge(models.Model):
    """
    Daily non-sport challenges.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='daily_challenges', verbose_name='کاربر')
    title = models.CharField(max_length=200, verbose_name='عنوان')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    
    date = models.DateField(default=timezone.now, verbose_name='تاریخ')
    is_completed = models.BooleanField(default=False, verbose_name='تکمیل شده')
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name='تاریخ تکمیل')
    
    points = models.PositiveIntegerField(default=5, verbose_name='امتیاز')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    
    class Meta:
        verbose_name = 'چالش روزانه'
        verbose_name_plural = 'چالش‌های روزانه'
        ordering = ['-date', '-created_at']
        unique_together = ('user', 'date')
    
    def __str__(self):
        return f'{self.title} - {self.date}'

