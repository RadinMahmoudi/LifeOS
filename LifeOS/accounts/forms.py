"""
Forms for accounts app.
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile


class CustomUserCreationForm(UserCreationForm):
    """Custom user creation form."""
    email = forms.EmailField(required=False, label='ایمیل')
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        labels = {
            'username': 'نام کاربری',
            'email': 'ایمیل',
            'password1': 'رمز عبور',
            'password2': 'تکرار رمز عبور',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'dir': 'ltr'})
        self.fields['email'].widget.attrs.update({'class': 'form-control', 'dir': 'ltr'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})


class ProfileUpdateForm(forms.ModelForm):
    """Profile update form."""
    class Meta:
        model = UserProfile
        fields = (
            'first_name_fa', 'last_name_fa', 'bio', 'avatar',
            'dark_mode', 'show_activities', 'show_notes',
            'show_goals', 'show_games', 'show_quotes'
        )
        labels = {
            'first_name_fa': 'نام (فارسی)',
            'last_name_fa': 'نام خانوادگی (فارسی)',
            'bio': 'درباره من',
            'avatar': 'عکس پروفایل',
            'dark_mode': 'حالت تاریک',
            'show_activities': 'نمایش فعالیت‌ها',
            'show_notes': 'نمایش یادداشت‌ها',
            'show_goals': 'نمایش اهداف',
            'show_games': 'نمایش بازی‌ها',
            'show_quotes': 'نمایش نقل‌قول‌ها',
        }
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'first_name_fa': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name_fa': forms.TextInput(attrs={'class': 'form-control'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control'}),
        }

