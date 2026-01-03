"""
User profile and settings models.
"""
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """
    Extended user profile with additional settings.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    # Personal information
    first_name_fa = models.CharField(max_length=100, blank=True, verbose_name='نام (فارسی)')
    last_name_fa = models.CharField(max_length=100, blank=True, verbose_name='نام خانوادگی (فارسی)')
    bio = models.TextField(blank=True, verbose_name='درباره من')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='عکس پروفایل')
    
    # Settings
    dark_mode = models.BooleanField(default=False, verbose_name='حالت تاریک')
    
    # Feature toggles
    show_activities = models.BooleanField(default=True, verbose_name='نمایش فعالیت‌ها')
    show_notes = models.BooleanField(default=True, verbose_name='نمایش یادداشت‌ها')
    show_goals = models.BooleanField(default=True, verbose_name='نمایش اهداف')
    show_games = models.BooleanField(default=True, verbose_name='نمایش بازی‌ها')
    show_quotes = models.BooleanField(default=True, verbose_name='نمایش نقل‌قول‌ها')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='آخرین بروزرسانی')
    
    class Meta:
        verbose_name = 'پروفایل کاربر'
        verbose_name_plural = 'پروفایل‌های کاربری'
    
    def __str__(self):
        return f'{self.user.username} Profile'
    
    def get_full_name_fa(self):
        """Return Persian full name."""
        if self.first_name_fa and self.last_name_fa:
            return f'{self.first_name_fa} {self.last_name_fa}'
        return self.user.username


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create user profile when a new user is created."""
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save user profile when user is saved."""
    if hasattr(instance, 'profile'):
        instance.profile.save()

