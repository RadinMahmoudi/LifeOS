"""
Views for activities app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from .models import Activity, ActivityType
from .forms import ActivityForm, ActivityTypeForm


@login_required
def activity_list(request):
    """List all activities for the current user."""
    activities = Activity.objects.filter(user=request.user)
    
    # Filter by date range if provided
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    activity_type_id = request.GET.get('activity_type')
    
    if date_from:
        activities = activities.filter(date__gte=date_from)
    if date_to:
        activities = activities.filter(date__lte=date_to)
    if activity_type_id:
        activities = activities.filter(activity_type_id=activity_type_id)
    
    # Get activity types for filter
    activity_types = ActivityType.objects.filter(user=request.user)
    
    # Statistics
    total_minutes = activities.aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
    total_activities = activities.count()
    
    context = {
        'activities': activities,
        'activity_types': activity_types,
        'total_minutes': total_minutes,
        'total_hours': round(total_minutes / 60, 2),
        'total_activities': total_activities,
    }
    return render(request, 'activities/list.html', context)


@login_required
def activity_create(request):
    """Create a new activity."""
    # If user has no activity types yet, redirect them to create one with an informative message
    if not ActivityType.objects.filter(user=request.user).exists():
        messages.info(request, 'ابتدا یک "نوع فعالیت" بسازید تا بتوانید فعالیت اضافه کنید. ۵ نوع فعالیت نمونه برای شما قابل ایجاد است.')
        return redirect('activities:type_create')

    if request.method == 'POST':
        form = ActivityForm(request.user, request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.user = request.user
            activity.save()
            messages.success(request, 'فعالیت با موفقیت ثبت شد!')
            return redirect('activities:list')
    else:
        form = ActivityForm(request.user)
    
    return render(request, 'activities/form.html', {'form': form, 'title': 'افزودن فعالیت جدید'})


@login_required
def activity_edit(request, pk):
    """Edit an existing activity."""
    activity = get_object_or_404(Activity, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = ActivityForm(request.user, request.POST, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, 'فعالیت با موفقیت بروزرسانی شد!')
            return redirect('activities:list')
    else:
        form = ActivityForm(request.user, instance=activity)
    
    return render(request, 'activities/form.html', {'form': form, 'activity': activity, 'title': 'ویرایش فعالیت'})


@login_required
def activity_delete(request, pk):
    """Delete an activity."""
    activity = get_object_or_404(Activity, pk=pk, user=request.user)
    
    if request.method == 'POST':
        activity.delete()
        messages.success(request, 'فعالیت با موفقیت حذف شد!')
        return redirect('activities:list')
    
    return render(request, 'activities/delete.html', {'activity': activity})


@login_required
def activity_statistics(request):
    """Show activity statistics."""
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    # Weekly statistics
    weekly_activities = Activity.objects.filter(user=request.user, date__gte=week_ago)
    weekly_minutes = weekly_activities.aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
    
    # Monthly statistics
    monthly_activities = Activity.objects.filter(user=request.user, date__gte=month_ago)
    monthly_minutes = monthly_activities.aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
    
    # Activity type statistics
    type_stats = Activity.objects.filter(user=request.user).values('activity_type__name').annotate(
        count=Count('id'),
        total_minutes=Sum('duration_minutes')
    ).order_by('-total_minutes')
    
    context = {
        'weekly_minutes': weekly_minutes,
        'weekly_hours': round(weekly_minutes / 60, 2),
        'monthly_minutes': monthly_minutes,
        'monthly_hours': round(monthly_minutes / 60, 2),
        'type_stats': type_stats,
    }
    return render(request, 'activities/statistics.html', context)


@login_required
def activity_type_list(request):
    """List all activity types."""
    activity_types = ActivityType.objects.filter(user=request.user)
    return render(request, 'activities/type_list.html', {'activity_types': activity_types})


@login_required
def activity_type_create(request):
    """Create a new activity type."""
    if request.method == 'POST':
        form = ActivityTypeForm(request.POST)
        if form.is_valid():
            activity_type = form.save(commit=False)
            activity_type.user = request.user
            activity_type.save()
            messages.success(request, 'نوع فعالیت با موفقیت ایجاد شد!')
            return redirect('activities:type_list')
    else:
        form = ActivityTypeForm()
    
    return render(request, 'activities/type_form.html', {'form': form})


@login_required
def activity_type_create_defaults(request):
    """Create a set of default activity types for the current user (invoked via UI)."""
    if request.method != 'POST':
        messages.info(request, 'برای ایجاد نمونه‌ها از دکمه استفاده کنید.')
        return redirect('activities:type_list')

    activity_types_data = [
        {'name': 'ورزش', 'name_en': 'Exercise', 'icon': '🏃', 'color': '#ef4444'},
        {'name': 'مطالعه', 'name_en': 'Reading', 'icon': '📚', 'color': '#3b82f6'},
        {'name': 'کار', 'name_en': 'Work', 'icon': '💼', 'color': '#10b981'},
        {'name': 'تفریح', 'name_en': 'Entertainment', 'icon': '🎮', 'color': '#f59e0b'},
        {'name': 'استراحت', 'name_en': 'Rest', 'icon': '😴', 'color': '#8b5cf6'},
    ]

    created = 0
    for data in activity_types_data:
        obj, was_created = ActivityType.objects.get_or_create(user=request.user, name=data['name'], defaults={
            'name_en': data['name_en'], 'icon': data['icon'], 'color': data['color']
        })
        if was_created:
            created += 1

    if created:
        messages.success(request, f'{created} نوع فعالیت نمونه ایجاد شد!')
    else:
        messages.info(request, 'همهٔ انواع فعالیت قبلاً وجود دارند.')

    return redirect('activities:type_list')
