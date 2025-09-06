from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.courses_list, name='courses_list'),
    path('<slug:slug>/', views.course_detail, name='course_detail'),
    path('<int:course_id>/enroll/', views.enroll, name='enroll'),
    path('<slug:course_slug>/lesson/<int:lesson_id>/', views.lesson_detail, name='lesson_detail'),
    path('<slug:course_slug>/progress/', views.course_progress, name='course_progress'),
    path('<int:course_id>/review/', views.add_review, name='add_review'),
]
