"""
Forms for goals app.
"""
from django import forms
from .models import Goal, WeeklyChallenge


class GoalForm(forms.ModelForm):
    """Form for creating/editing goals."""
    class Meta:
        model = Goal
        fields = ('title', 'description', 'goal_type', 'target_value', 'current_value', 'start_date', 'target_date')
        labels = {
            'title': 'عنوان',
            'description': 'توضیحات',
            'goal_type': 'نوع هدف',
            'target_value': 'مقدار هدف',
            'current_value': 'مقدار فعلی',
            'start_date': 'تاریخ شروع',
            'target_date': 'تاریخ هدف',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'goal_type': forms.Select(attrs={'class': 'form-select'}),
            'target_value': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'current_value': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'target_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }


class WeeklyChallengeForm(forms.ModelForm):
    """Form for creating/editing weekly challenges."""
    class Meta:
        model = WeeklyChallenge
        fields = ('title', 'description', 'week_start', 'week_end', 'target_value', 'current_value', 'points')
        labels = {
            'title': 'عنوان',
            'description': 'توضیحات',
            'week_start': 'شروع هفته',
            'week_end': 'پایان هفته',
            'target_value': 'مقدار هدف',
            'current_value': 'مقدار فعلی',
            'points': 'امتیاز',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'week_start': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'week_end': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'target_value': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'current_value': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'points': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

