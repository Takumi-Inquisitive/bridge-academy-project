from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from .models import Course, Lesson, Enrollment, Progress, CourseReview
from core.models import Category

def courses_list(request):
    """Display all published courses with filtering and pagination"""
    courses = Course.objects.filter(status='published').select_related('category', 'instructor')
    
    # Filtering
    category = request.GET.get('category')
    difficulty = request.GET.get('difficulty')
    search = request.GET.get('search')
    
    if category:
        courses = courses.filter(category__slug=category)
    
    if difficulty:
        courses = courses.filter(difficulty=difficulty)
    
    if search:
        courses = courses.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(category__name__icontains=search)
        )
    
    # Pagination
    paginator = Paginator(courses, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get categories for filter
    categories = Category.objects.all()
    
    context = {
        'courses': page_obj,
        'categories': categories,
        'difficulties': Course.DIFFICULTY_CHOICES,
        'current_category': category,
        'current_difficulty': difficulty,
        'search_query': search,
    }
    return render(request, 'courses/courses_list.html', context)

def course_detail(request, slug):
    """Display detailed information about a specific course"""
    course = get_object_or_404(Course, slug=slug, status='published')
    
    # Check if user is enrolled
    is_enrolled = False
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course,
            is_active=True
        ).exists()
    
    # Get course lessons
    lessons = course.lessons.all()
    
    # Get course reviews
    reviews = CourseReview.objects.filter(course=course).select_related('student')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    
    # Get related courses
    related_courses = Course.objects.filter(
        category=course.category,
        status='published'
    ).exclude(id=course.id)[:3]
    
    context = {
        'course': course,
        'lessons': lessons,
        'is_enrolled': is_enrolled,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
        'related_courses': related_courses,
    }
    return render(request, 'courses/course_detail.html', context)

@login_required
def enroll(request, course_id):
    """Enroll a student in a course"""
    course = get_object_or_404(Course, id=course_id, status='published')
    
    # Check if already enrolled
    if Enrollment.objects.filter(student=request.user, course=course).exists():
        messages.warning(request, 'You are already enrolled in this course.')
        return redirect('course_detail', slug=course.slug)
    
    # Create enrollment
    Enrollment.objects.create(student=request.user, course=course)
    messages.success(request, f'Successfully enrolled in {course.title}!')
    
    return redirect('course_detail', slug=course.slug)

@login_required
def lesson_detail(request, course_slug, lesson_id):
    """Display lesson content and track progress"""
    course = get_object_or_404(Course, slug=course_slug, status='published')
    lesson = get_object_or_404(Lesson, id=lesson_id, course=course)
    
    # Check if user is enrolled
    enrollment = Enrollment.objects.filter(
        student=request.user,
        course=course,
        is_active=True
    ).first()
    
    if not enrollment:
        messages.error(request, 'You must be enrolled to access this lesson.')
        return redirect('course_detail', slug=course.slug)
    
    # Get next and previous lessons
    lessons = list(course.lessons.all())
    current_index = lessons.index(lesson)
    next_lesson = lessons[current_index + 1] if current_index < len(lessons) - 1 else None
    prev_lesson = lessons[current_index - 1] if current_index > 0 else None
    
    # Mark lesson as completed if not already
    progress, created = Progress.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )
    
    if not progress.is_completed:
        progress.is_completed = True
        progress.save()
    
    context = {
        'course': course,
        'lesson': lesson,
        'next_lesson': next_lesson,
        'prev_lesson': prev_lesson,
        'enrollment': enrollment,
    }
    return render(request, 'courses/lesson_detail.html', context)

@login_required
def course_progress(request, course_slug):
    """Display course progress for enrolled students"""
    course = get_object_or_404(Course, slug=course_slug)
    
    # Check if user is enrolled
    enrollment = Enrollment.objects.filter(
        student=request.user,
        course=course,
        is_active=True
    ).first()
    
    if not enrollment:
        messages.error(request, 'You must be enrolled to view course progress.')
        return redirect('course_detail', slug=course.slug)
    
    # Get progress for all lessons
    lessons = course.lessons.all()
    progress_data = []
    
    for lesson in lessons:
        progress, created = Progress.objects.get_or_create(
            student=request.user,
            lesson=lesson
        )
        
        progress_data.append({
            'lesson': lesson,
            'progress': progress,
        })
    
    # Calculate overall progress
    total_lessons = len(lessons)
    completed_lessons = sum(1 for p in progress_data if p['progress'].is_completed)
    overall_progress = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
    
    context = {
        'course': course,
        'progress_data': progress_data,
        'overall_progress': round(overall_progress, 1),
        'total_lessons': total_lessons,
        'completed_lessons': completed_lessons,
    }
    return render(request, 'courses/course_progress.html', context)

@login_required
def add_review(request, course_id):
    """Add a review for a completed course"""
    if request.method != 'POST':
        return redirect('course_detail', slug=course.slug)
    
    course = get_object_or_404(Course, id=course_id)
    rating = request.POST.get('rating')
    comment = request.POST.get('comment')
    
    if not rating or not comment:
        messages.error(request, 'Please provide both rating and comment.')
        return redirect('course_detail', slug=course.slug)
    
    # Check if user has already reviewed this course
    if CourseReview.objects.filter(student=request.user, course=course).exists():
        messages.warning(request, 'You have already reviewed this course.')
        return redirect('course_detail', slug=course.slug)
    
    # Create review
    CourseReview.objects.create(
        student=request.user,
        course=course,
        rating=int(rating),
        comment=comment
    )
    
    messages.success(request, 'Your review has been added successfully!')
    return redirect('course_detail', slug=course.slug)
