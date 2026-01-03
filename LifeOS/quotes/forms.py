"""
Forms for quotes app.
"""
from django import forms
from .models import Quote, PersonalMessage


class QuoteForm(forms.ModelForm):
    """Form for creating/editing quotes."""
    class Meta:
        model = Quote
        fields = ('text', 'author', 'quote_type', 'is_favorite', 'is_personal_message')
        labels = {
            'text': 'متن',
            'author': 'نویسنده',
            'quote_type': 'نوع',
            'is_favorite': 'مورد علاقه',
            'is_personal_message': 'پیام شخصی',
        }
        widgets = {
            'text': forms.Textarea(attrs={'rows': 5, 'class': 'form-control', 'dir': 'rtl'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'quote_type': forms.Select(attrs={'class': 'form-select'}),
            'is_favorite': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_personal_message': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class PersonalMessageForm(forms.ModelForm):
    """Form for creating personal messages."""
    class Meta:
        model = PersonalMessage
        fields = ('message', 'date', 'is_active')
        labels = {
            'message': 'پیام',
            'date': 'تاریخ',
            'is_active': 'فعال',
        }
        widgets = {
            'message': forms.Textarea(attrs={'rows': 8, 'class': 'form-control', 'dir': 'rtl'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

