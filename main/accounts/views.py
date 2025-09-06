from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserChangeForm
from django.db import transaction
from .forms import UserProfileForm
from core.models import UserProfile

@login_required
def profile_view(request):
    """User profile view with editing capability"""
    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)
    
    if request.method == 'POST':
        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if profile_form.is_valid():
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        profile_form = UserProfileForm(instance=profile)
    
    context = {
        'profile_form': profile_form,
        'profile': profile,
    }
    return render(request, 'accounts/profile.html', context)

@login_required
def profile_edit(request):
    """Edit user profile"""
    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)
    
    if request.method == 'POST':
        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if profile_form.is_valid():
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        profile_form = UserProfileForm(instance=profile)
    
    context = {
        'profile_form': profile_form,
        'profile': profile,
    }
    return render(request, 'accounts/profile_edit.html', context)

def user_profile(request, username):
    """Public profile view for other users"""
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(UserProfile, user=user)
    
    context = {
        'profile_user': user,
        'profile': profile,
    }
    return render(request, 'accounts/user_profile.html', context)

@login_required
def dashboard_redirect(request):
    """Redirect to appropriate dashboard based on user type"""
    try:
        profile = request.user.profile
        if profile.user_type == 'instructor':
            return redirect('instructor_dashboard')
        elif profile.user_type == 'admin':
            return redirect('admin_dashboard')
        else:
            return redirect('dashboard')
    except UserProfile.DoesNotExist:
        # Create profile if it doesn't exist
        UserProfile.objects.create(user=request.user)
        return redirect('dashboard')

@login_required
def instructor_dashboard(request):
    """Instructor dashboard showing courses they teach"""
    user = request.user
    
    # Check if user is an instructor
    try:
        profile = user.profile
        if profile.user_type != 'instructor':
            messages.error(request, 'Access denied. Instructor privileges required.')
            return redirect('dashboard')
    except UserProfile.DoesNotExist:
        messages.error(request, 'Profile not found.')
        return redirect('dashboard')
    
    # Get courses taught by this instructor
    from courses.models import Course
    courses_taught = Course.objects.filter(
        instructor=user,
        status='published'
    ).order_by('-created_at')
    
    # Get enrollment statistics
    total_enrollments = 0
    for course in courses_taught:
        total_enrollments += course.get_enrollment_count()
    
    context = {
        'courses_taught': courses_taught,
        'total_enrollments': total_enrollments,
        'total_courses': courses_taught.count(),
    }
    return render(request, 'accounts/instructor_dashboard.html', context)

@login_required
def admin_dashboard(request):
    """Admin dashboard with site statistics"""
    user = request.user
    
    # Check if user is an admin
    try:
        profile = user.profile
        if profile.user_type != 'admin':
            messages.error(request, 'Access denied. Administrator privileges required.')
            return redirect('dashboard')
    except UserProfile.DoesNotExist:
        messages.error(request, 'Profile not found.')
        return redirect('dashboard')
    
    # Get site statistics
    from courses.models import Course, Enrollment
    from core.models import UserProfile
    
    total_courses = Course.objects.count()
    total_students = UserProfile.objects.filter(user_type='student').count()
    total_instructors = UserProfile.objects.filter(user_type='instructor').count()
    total_enrollments = Enrollment.objects.count()
    
    # Get recent activities
    recent_courses = Course.objects.order_by('-created_at')[:5]
    recent_enrollments = Enrollment.objects.select_related('student', 'course').order_by('-enrolled_at')[:5]
    
    context = {
        'total_courses': total_courses,
        'total_students': total_students,
        'total_instructors': total_instructors,
        'total_enrollments': total_enrollments,
        'recent_courses': recent_courses,
        'recent_enrollments': recent_enrollments,
    }
    return render(request, 'accounts/admin_dashboard.html', context)
