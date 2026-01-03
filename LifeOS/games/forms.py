"""
Forms for games app.
"""
from django import forms
from .models import DailyChallenge


class DailyChallengeForm(forms.ModelForm):
    """Form for creating daily challenges."""
    class Meta:
        model = DailyChallenge
        fields = ('title', 'description', 'date', 'points')
        labels = {
            'title': 'عنوان',
            'description': 'توضیحات',
            'date': 'تاریخ',
            'points': 'امتیاز',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'points': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

