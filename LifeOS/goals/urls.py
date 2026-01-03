"""
URLs for goals app.
"""
from django.urls import path
from . import views

app_name = 'goals'

urlpatterns = [
    path('', views.goal_list, name='list'),
    path('create/', views.goal_create, name='create'),
    path('<int:pk>/', views.goal_detail, name='detail'),
    path('<int:pk>/edit/', views.goal_edit, name='edit'),
    path('<int:pk>/delete/', views.goal_delete, name='delete'),
    path('<int:pk>/update-progress/', views.goal_update_progress, name='update_progress'),
    path('challenges/', views.weekly_challenge_list, name='challenges'),
    path('challenges/create/', views.weekly_challenge_create, name='challenge_create'),
]

