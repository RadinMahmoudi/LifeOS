"""
URL configuration for lifedashboard project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Configure admin site for Persian
admin.site.site_header = 'مدیریت داشبورد شخصی'
admin.site.site_title = 'داشبورد شخصی'
admin.site.index_title = 'پنل مدیریت'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),
    path('accounts/', include('accounts.urls')),
    path('activities/', include('activities.urls')),
    path('notes/', include('notes.urls')),
    path('goals/', include('goals.urls')),
    path('games/', include('games.urls')),
    path('quotes/', include('quotes.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

