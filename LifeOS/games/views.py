"""
Views for games app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from django.db.models import Max
from .models import GameScore, DailyChallenge
from .forms import DailyChallengeForm


@login_required
def game_list(request):
    """List available games."""
    # Get user's best scores
    best_scores = GameScore.objects.filter(user=request.user).values('game_type').annotate(
        best_score=Max('score')
    )
    
    context = {
        'best_scores': {score['game_type']: score['best_score'] for score in best_scores},
    }
    return render(request, 'games/list.html', context)


@login_required
def game_play(request, game_type):
    """Play a specific game. If a dedicated template exists (e.g. games/math.html), render it; otherwise fall back to generic play view."""
    valid_games = ['memory', 'math', 'word', 'puzzle', 'focus', 'nback', 'reaction']
    if game_type not in valid_games:
        messages.error(request, 'بازی انتخاب شده معتبر نیست!')
        return redirect('games:list')

    # Try rendering a dedicated template first
    template_name = f'games/{game_type}.html'
    try:
        return render(request, template_name)
    except Exception:
        # Fallback to generic player which uses JS to render the requested game
        context = {
            'game_type': game_type,
        }
        return render(request, 'games/play.html', context)


@login_required
def game_save_score(request):
    """Save game score via AJAX."""
    if request.method == 'POST':
        game_type = request.POST.get('game_type')
        score = int(request.POST.get('score', 0))
        level = int(request.POST.get('level', 1))
        
        GameScore.objects.create(
            user=request.user,
            game_type=game_type,
            score=score,
            level=level,
        )
        
        return JsonResponse({'success': True, 'message': 'امتیاز شما ذخیره شد!'})
    
    return JsonResponse({'success': False, 'message': 'درخواست نامعتبر!'})




