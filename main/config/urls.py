from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.views import search_courses

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),  # Home route
    path('courses/', include('courses.urls')), # courses route
    path('accounts/', include('accounts.urls')), # Accounts route
    path('search/', search_courses, name='search_courses'), # Search functionality
    path('accounts/', include('allauth.urls')), # Django Allauth
    path('accounts/', include('allauth.socialaccount.urls')), # Social accounts (Google OAuth)
]

# Media files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)