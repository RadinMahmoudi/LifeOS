"""
Context processors for dashboard app.
"""
from django.utils import timezone
from django.conf import settings


def dashboard_context(request):
    """
    Add common context variables to all templates.
    """
    context = {}
    
    if request.user.is_authenticated:
        # Get user profile if exists
        if hasattr(request.user, 'profile'):
            context['user_profile'] = request.user.profile
            context['dark_mode'] = request.user.profile.dark_mode
        else:
            context['dark_mode'] = False
        
        # User display name (Persian if available)
        if hasattr(request.user, 'profile') and request.user.profile.first_name_fa:
            context['user_display_name'] = request.user.profile.get_full_name_fa()
        else:
            context['user_display_name'] = request.user.username

    # expose registration toggle and resolved login URL
    context['allow_registration'] = getattr(settings, 'ALLOW_REGISTRATION', True)
    context['login_url'] = settings.LOGIN_URL
    return context

