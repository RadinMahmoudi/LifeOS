"""
URLs for dashboard app.
"""
from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),  # Home page with game (no login required)
    path('dashboard/', views.index, name='index'),  # Main dashboard (login required)
]
