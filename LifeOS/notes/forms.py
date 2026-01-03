"""
Forms for notes app.
"""
from django import forms
from .models import Note, NoteCategory


class NoteCategoryForm(forms.ModelForm):
    """Form for creating/editing note categories."""
    class Meta:
        model = NoteCategory
        fields = ('name', 'color')
        labels = {
            'name': 'نام',
            'color': 'رنگ',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'type': 'color', 'class': 'form-control form-control-color'}),
        }


class NoteForm(forms.ModelForm):
    """Form for creating/editing notes."""
    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = NoteCategory.objects.filter(user=user)
    
    class Meta:
        model = Note
        fields = ('category', 'title', 'content', 'is_markdown')
        labels = {
            'category': 'دسته‌بندی',
            'title': 'عنوان',
            'content': 'محتوا',
            'is_markdown': 'استفاده از Markdown',
        }
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'rows': 15, 'class': 'form-control', 'dir': 'rtl'}),
            'is_markdown': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

