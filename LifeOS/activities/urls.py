"""
URLs for activities app.
"""
from django.urls import path
from . import views

app_name = 'activities'

urlpatterns = [
    path('', views.activity_list, name='list'),
    path('create/', views.activity_create, name='create'),
    path('<int:pk>/edit/', views.activity_edit, name='edit'),
    path('<int:pk>/delete/', views.activity_delete, name='delete'),
    path('statistics/', views.activity_statistics, name='statistics'),
    path('types/', views.activity_type_list, name='type_list'),
    path('types/create/', views.activity_type_create, name='type_create'),
    path('types/create-defaults/', views.activity_type_create_defaults, name='type_create_defaults'),
]

