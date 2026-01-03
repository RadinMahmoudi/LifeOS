"""
Quotes and personal messages models.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import random


class Quote(models.Model):
    """
    Motivational quotes and personal messages.
    """
    QUOTE_TYPE_CHOICES = [
        ('motivational', 'انگیزشی'),
        ('personal', 'شخصی'),
        ('wisdom', 'حکمت'),
        ('favorite', 'مورد علاقه'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quotes', verbose_name='کاربر', null=True, blank=True)
    text = models.TextField(verbose_name='متن')
    author = models.CharField(max_length=200, blank=True, verbose_name='نویسنده')
    quote_type = models.CharField(max_length=20, choices=QUOTE_TYPE_CHOICES, default='motivational', verbose_name='نوع')
    is_favorite = models.BooleanField(default=False, verbose_name='مورد علاقه')
    is_personal_message = models.BooleanField(default=False, verbose_name='پیام شخصی')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')
    
    class Meta:
        verbose_name = 'نقل‌قول'
        verbose_name_plural = 'نقل‌قول‌ها'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.text[:50] + '...' if len(self.text) > 50 else self.text
    
    @classmethod
    def get_daily_quote(cls, user=None):
        """Get a random quote for today."""
        quotes = cls.objects.filter(user=user) if user else cls.objects.filter(user__isnull=True)
        if quotes.exists():
            return random.choice(quotes)
        return None


class PersonalMessage(models.Model):
    """
    Personal messages written by the son for the father.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='personal_messages', verbose_name='کاربر')
    message = models.TextField(verbose_name='پیام')
    date = models.DateField(default=timezone.now, verbose_name='تاریخ')
    is_active = models.BooleanField(default=True, verbose_name='فعال')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    
    class Meta:
        verbose_name = 'پیام شخصی'
        verbose_name_plural = 'پیام‌های شخصی'
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f'پیام شخصی - {self.date}'

