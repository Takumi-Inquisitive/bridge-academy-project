from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('profile/<str:username>/', views.user_profile, name='user_profile'),
    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),
    path('instructor-dashboard/', views.instructor_dashboard, name='instructor_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
