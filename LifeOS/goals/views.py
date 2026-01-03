"""
Views for goals app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Goal, WeeklyChallenge
from .forms import GoalForm, WeeklyChallengeForm


@login_required
def goal_list(request):
    """List all goals."""
    goals = Goal.objects.filter(user=request.user)
    
    # Filter by type
    goal_type = request.GET.get('type')
    if goal_type:
        goals = goals.filter(goal_type=goal_type)
    
    active_goals = goals.filter(is_completed=False)
    completed_goals = goals.filter(is_completed=True)
    
    context = {
        'active_goals': active_goals,
        'completed_goals': completed_goals,
        'selected_type': goal_type,
    }
    return render(request, 'goals/list.html', context)


@login_required
def goal_detail(request, pk):
    """View a single goal."""
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    return render(request, 'goals/detail.html', {'goal': goal})


@login_required
def goal_create(request):
    """Create a new goal."""
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            goal = form.save(commit=False)
            goal.user = request.user
            goal.save()
            messages.success(request, 'هدف با موفقیت ایجاد شد!')
            return redirect('goals:detail', pk=goal.pk)
    else:
        form = GoalForm()
    
    return render(request, 'goals/form.html', {'form': form, 'title': 'ایجاد هدف جدید'})


@login_required
def goal_edit(request, pk):
    """Edit an existing goal."""
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = GoalForm(request.POST, instance=goal)
        if form.is_valid():
            goal = form.save(commit=False)
            # Check if goal is completed
            if goal.target_value and goal.current_value >= goal.target_value:
                goal.is_completed = True
                if not goal.completed_at:
                    goal.completed_at = timezone.now()
            form.save()
            messages.success(request, 'هدف با موفقیت بروزرسانی شد!')
            return redirect('goals:detail', pk=goal.pk)
    else:
        form = GoalForm(instance=goal)
    
    return render(request, 'goals/form.html', {'form': form, 'goal': goal, 'title': 'ویرایش هدف'})


@login_required
def goal_delete(request, pk):
    """Delete a goal."""
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    
    if request.method == 'POST':
        goal.delete()
        messages.success(request, 'هدف با موفقیت حذف شد!')
        return redirect('goals:list')
    
    return render(request, 'goals/delete.html', {'goal': goal})


@login_required
def goal_update_progress(request, pk):
    """Update goal progress."""
    goal = get_object_or_404(Goal, pk=pk, user=request.user)
    
    if request.method == 'POST':
        current_value = int(request.POST.get('current_value', 0))
        goal.current_value = current_value
        
        # Check if goal is completed
        if goal.target_value and goal.current_value >= goal.target_value:
            goal.is_completed = True
            if not goal.completed_at:
                goal.completed_at = timezone.now()
            messages.success(request, 'تبریک! شما این هدف را به پایان رساندید! 🎉')
        else:
            goal.is_completed = False
            goal.completed_at = None
            messages.success(request, 'پیشرفت هدف بروزرسانی شد!')
        
        goal.save()
        return redirect('goals:detail', pk=goal.pk)
    
    return redirect('goals:detail', pk=goal.pk)


@login_required
def weekly_challenge_list(request):
    """List weekly challenges."""
    today = timezone.now().date()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    
    challenges = WeeklyChallenge.objects.filter(user=request.user)
    current_challenge = challenges.filter(week_start__lte=today, week_end__gte=today).first()
    past_challenges = challenges.filter(week_end__lt=today).order_by('-week_start')[:10]
    
    context = {
        'current_challenge': current_challenge,
        'past_challenges': past_challenges,
        'week_start': week_start,
        'week_end': week_end,
    }
    return render(request, 'goals/challenges.html', context)


@login_required
def weekly_challenge_create(request):
    """Create a new weekly challenge."""
    if request.method == 'POST':
        form = WeeklyChallengeForm(request.POST)
        if form.is_valid():
            challenge = form.save(commit=False)
            challenge.user = request.user
            challenge.save()
            messages.success(request, 'چالش هفتگی با موفقیت ایجاد شد!')
            return redirect('goals:challenges')
    else:
        form = WeeklyChallengeForm()
    
    return render(request, 'goals/challenge_form.html', {'form': form})

