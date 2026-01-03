"""
Views for quotes app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Quote, PersonalMessage
from .forms import QuoteForm, PersonalMessageForm


@login_required
def quote_list(request):
    """List all quotes."""
    quotes = Quote.objects.filter(user=request.user) | Quote.objects.filter(user__isnull=True)
    
    # Filter by type
    quote_type = request.GET.get('type')
    if quote_type:
        quotes = quotes.filter(quote_type=quote_type)
    
    # Filter favorites
    favorites_only = request.GET.get('favorites')
    if favorites_only == 'true':
        quotes = quotes.filter(is_favorite=True)
    
    context = {
        'quotes': quotes.distinct(),
        'selected_type': quote_type,
        'favorites_only': favorites_only,
    }
    return render(request, 'quotes/list.html', context)


@login_required
def quote_detail(request, pk):
    """View a single quote."""
    quote = get_object_or_404(Quote, pk=pk)
    return render(request, 'quotes/detail.html', {'quote': quote})


@login_required
def quote_create(request):
    """Create a new quote."""
    if request.method == 'POST':
        form = QuoteForm(request.POST)
        if form.is_valid():
            quote = form.save(commit=False)
            quote.user = request.user
            quote.save()
            messages.success(request, 'نقل‌قول با موفقیت اضافه شد!')
            return redirect('quotes:list')
    else:
        form = QuoteForm()
    
    return render(request, 'quotes/form.html', {'form': form, 'title': 'افزودن نقل‌قول جدید'})


@login_required
def quote_toggle_favorite(request, pk):
    """Toggle favorite status of a quote."""
    quote = get_object_or_404(Quote, pk=pk)
    
    if request.method == 'POST':
        quote.is_favorite = not quote.is_favorite
        quote.save()
        status = 'به' if quote.is_favorite else 'از'
        messages.success(request, f'نقل‌قول {status} علاقه‌مندی‌ها اضافه شد!')
        return redirect('quotes:detail', pk=quote.pk)
    
    return redirect('quotes:list')


@login_required
def personal_message_list(request):
    """List personal messages."""
    messages_list = PersonalMessage.objects.filter(user=request.user, is_active=True).order_by('-date')
    
    # Get today's message
    today = timezone.now().date()
    today_message = messages_list.filter(date=today).first()
    
    context = {
        'messages': messages_list,
        'today_message': today_message,
    }
    return render(request, 'quotes/personal_messages.html', context)


@login_required
def personal_message_create(request):
    """Create a personal message (typically by the son)."""
    if request.method == 'POST':
        form = PersonalMessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.user = request.user
            message.save()
            messages.success(request, 'پیام شخصی با موفقیت ایجاد شد!')
            return redirect('quotes:personal_messages')
    else:
        form = PersonalMessageForm()
    
    return render(request, 'quotes/message_form.html', {'form': form})

