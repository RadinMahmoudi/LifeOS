"""
URLs for games app.
"""
from django.urls import path
from . import views

app_name = 'games'

urlpatterns = [
    path('', views.game_list, name='list'),
    path('play/<str:game_type>/', views.game_play, name='play'),
    path('save-score/', views.game_save_score, name='save_score'),
]

