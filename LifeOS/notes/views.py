"""
Views for notes app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Note, NoteCategory
from .forms import NoteForm, NoteCategoryForm


@login_required
def note_list(request):
    """List all notes with search functionality."""
    notes = Note.objects.filter(user=request.user)
    
    # Search functionality
    search_query = request.GET.get('search', '')
    category_id = request.GET.get('category')
    
    if search_query:
        notes = notes.filter(Q(title__icontains=search_query) | Q(content__icontains=search_query))
    
    if category_id:
        notes = notes.filter(category_id=category_id)
    
    categories = NoteCategory.objects.filter(user=request.user)
    
    context = {
        'notes': notes,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }
    return render(request, 'notes/list.html', context)


@login_required
def note_detail(request, pk):
    """View a single note."""
    note = get_object_or_404(Note, pk=pk, user=request.user)
    return render(request, 'notes/detail.html', {'note': note})


@login_required
def note_create(request):
    """Create a new note."""
    if request.method == 'POST':
        form = NoteForm(request.user, request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            messages.success(request, 'یادداشت با موفقیت ایجاد شد!')
            return redirect('notes:detail', pk=note.pk)
    else:
        form = NoteForm(request.user)
    
    return render(request, 'notes/form.html', {'form': form, 'title': 'ایجاد یادداشت جدید'})


@login_required
def note_edit(request, pk):
    """Edit an existing note."""
    note = get_object_or_404(Note, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = NoteForm(request.user, request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, 'یادداشت با موفقیت بروزرسانی شد!')
            return redirect('notes:detail', pk=note.pk)
    else:
        form = NoteForm(request.user, instance=note)
    
    return render(request, 'notes/form.html', {'form': form, 'note': note, 'title': 'ویرایش یادداشت'})


@login_required
def note_delete(request, pk):
    """Delete a note."""
    note = get_object_or_404(Note, pk=pk, user=request.user)
    
    if request.method == 'POST':
        note.delete()
        messages.success(request, 'یادداشت با موفقیت حذف شد!')
        return redirect('notes:list')
    
    return render(request, 'notes/delete.html', {'note': note})


@login_required
def category_list(request):
    """List all note categories."""
    categories = NoteCategory.objects.filter(user=request.user)
    return render(request, 'notes/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    """Create a new note category."""
    if request.method == 'POST':
        form = NoteCategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
            messages.success(request, 'دسته‌بندی با موفقیت ایجاد شد!')
            return redirect('notes:category_list')
    else:
        form = NoteCategoryForm()
    
    return render(request, 'notes/category_form.html', {'form': form})


@login_required
def category_create_defaults(request):
    """Create several default note categories for the current user (invoked via UI)."""
    if request.method != 'POST':
        messages.info(request, 'برای ایجاد نمونه‌ها از دکمه استفاده کنید.')
        return redirect('notes:category_list')

    defaults = [
        ('شخصی', '#ef4444'),
        ('کار', '#3b82f6'),
        ('ایده‌ها', '#f59e0b'),
        ('خریدها', '#10b981'),
        ('روزانه', '#8b5cf6'),
    ]

    created = 0
    for name, color in defaults:
        obj, was_created = NoteCategory.objects.get_or_create(user=request.user, name=name, defaults={'color': color})
        if was_created:
            created += 1

    if created:
        messages.success(request, f'{created} دسته‌بندی نمونه ایجاد شد!')
    else:
        messages.info(request, 'همهٔ دسته‌بندی‌ها قبلاً وجود دارند.')

    return redirect('notes:category_list')

