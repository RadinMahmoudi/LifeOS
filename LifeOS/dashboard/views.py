"""
Dashboard views.
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum, Count, Q
from django.db import OperationalError
import logging

logger = logging.getLogger(__name__)

# Import models from other apps
from activities.models import Activity
from notes.models import Note
from goals.models import Goal, WeeklyChallenge
from games.models import DailyChallenge
from quotes.models import Quote, PersonalMessage


def home(request):
    """
    Home page with a simple game.
    No login required - this is the landing page.
    """
    # Auto-login for single user mode if not authenticated
    if not request.user.is_authenticated:
        try:
            # Try to find 'radin' or fallback to first user
            user = User.objects.filter(username='radin').first() or User.objects.first()
            if user:
                user.backend = 'django.contrib.auth.backends.ModelBackend'
                login(request, user)
        except OperationalError as e:
            # Database is unavailable; log and continue without auto-login
            logger.warning('Database unavailable on home view: %s', e)

    return render(request, 'dashboard/home.html')


def index(request):
    """
    Main dashboard view with personalized summary.
    """
    # Auto-login for single user mode if not authenticated
    if not request.user.is_authenticated:
        try:
            # Try to find 'radin' or fallback to first user
            user = User.objects.filter(username='radin').first() or User.objects.first()
            if user:
                user.backend = 'django.contrib.auth.backends.ModelBackend'
                login(request, user)
        except OperationalError as e:
            logger.warning('Database unavailable during auto-login: %s', e)
            # If DB is down, show a friendly maintenance page for the dashboard
            return render(request, 'dashboard/unavailable.html', status=503)
    
    try:
        today = timezone.now().date()
        week_start = today - timedelta(days=today.weekday())
        
        # Get user profile
        profile = request.user.profile if hasattr(request.user, 'profile') else None
        
        # Daily activities summary
        today_activities = Activity.objects.filter(user=request.user, date=today)
        today_activities_count = today_activities.count()
        today_activities_minutes = today_activities.aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
        
        # Weekly activities summary
        week_activities = Activity.objects.filter(user=request.user, date__gte=week_start)
        week_activities_minutes = week_activities.aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
        
        # Recent notes
        recent_notes = Note.objects.filter(user=request.user).order_by('-updated_at')[:5]
        
        # Active goals
        active_goals = Goal.objects.filter(user=request.user, is_completed=False).order_by('-created_at')[:5]
        
        # Today's daily challenge
        today_challenge = DailyChallenge.objects.filter(user=request.user, date=today, is_completed=False).first()
        
        # Weekly challenge
        week_end = week_start + timedelta(days=6)
        weekly_challenge = WeeklyChallenge.objects.filter(
            user=request.user,
            week_start__lte=today,
            week_end__gte=today,
            is_completed=False
        ).first()
        
        # Daily quote
        daily_quote = Quote.get_daily_quote(user=request.user)
        
        # Today's personal message
        today_message = PersonalMessage.objects.filter(user=request.user, date=today, is_active=True).first()
    except OperationalError as e:
        logger.error('Database OperationalError while building dashboard context: %s', e)
        return render(request, 'dashboard/unavailable.html', status=503)
    
    context = {
        'profile': profile,
        'today_activities': today_activities,
        'today_activities_count': today_activities_count,
        'today_activities_minutes': today_activities_minutes,
        'today_activities_hours': round(today_activities_minutes / 60, 2),
        'week_activities_hours': round(week_activities_minutes / 60, 2),
        'recent_notes': recent_notes,
        'active_goals': active_goals,
        'today_challenge': today_challenge,
        'weekly_challenge': weekly_challenge,
        'daily_quote': daily_quote,
        'today_message': today_message,
        'today': today,
    }

    # If the frontend requests an AJAX/partial load (ajax=1), return just the inner content
    if request.GET.get('ajax') == '1':
        return render(request, 'dashboard/index_partial.html', context)

    return render(request, 'dashboard/index.html', context)
