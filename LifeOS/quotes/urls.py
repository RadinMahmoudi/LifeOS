"""
URLs for quotes app.
"""
from django.urls import path
from . import views

app_name = 'quotes'

urlpatterns = [
    path('', views.quote_list, name='list'),
    path('create/', views.quote_create, name='create'),
    path('<int:pk>/', views.quote_detail, name='detail'),
    path('<int:pk>/toggle-favorite/', views.quote_toggle_favorite, name='toggle_favorite'),
    path('personal-messages/', views.personal_message_list, name='personal_messages'),
    path('personal-messages/create/', views.personal_message_create, name='personal_message_create'),
]

