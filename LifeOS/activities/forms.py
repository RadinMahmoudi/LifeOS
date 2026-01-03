"""
Forms for activities app.
"""
from django import forms
from .models import Activity, ActivityType


class ActivityTypeForm(forms.ModelForm):
    """Form for creating/editing activity types."""
    class Meta:
        model = ActivityType
        fields = ('name', 'name_en', 'icon', 'color')
        labels = {
            'name': 'نام',
            'name_en': 'نام انگلیسی',
            'icon': 'آیکون',
            'color': 'رنگ',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'name_en': forms.TextInput(attrs={'class': 'form-control', 'dir': 'ltr'}),
            'icon': forms.TextInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'type': 'color', 'class': 'form-control form-control-color'}),
        }


class ActivityForm(forms.ModelForm):
    """Form for creating/editing activities."""
    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['activity_type'].queryset = ActivityType.objects.filter(user=user)
    
    class Meta:
        model = Activity
        fields = ('activity_type', 'title', 'description', 'duration_minutes', 'date', 'notes')
        labels = {
            'activity_type': 'نوع فعالیت',
            'title': 'عنوان',
            'description': 'توضیحات',
            'duration_minutes': 'مدت زمان (دقیقه)',
            'date': 'تاریخ',
            'notes': 'یادداشت‌ها',
        }
        widgets = {
            'activity_type': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
        }

