from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Category, Testimonial, FAQ, Contact
from courses.models import Course, Enrollment
from django.contrib.auth.models import User

def home(request):
    """Home page with featured courses and testimonials"""
    featured_courses = Course.objects.filter(
        status='published', 
        is_featured=True
    )[:6]
    
    testimonials = Testimonial.objects.filter(is_approved=True)[:3]
    
    # Get course statistics
    total_courses = Course.objects.filter(status='published').count()
    total_students = User.objects.filter(profile__user_type='student').count()
    
    context = {
        'featured_courses': featured_courses,
        'testimonials': testimonials,
        'total_courses': total_courses,
        'total_students': total_students,
    }
    return render(request, 'core/home.html', context)

def about(request):
    """About page with company information"""
    testimonials = Testimonial.objects.filter(is_approved=True)[:6]
    instructors = User.objects.filter(profile__user_type='instructor')[:4]
    
    context = {
        'testimonials': testimonials,
        'instructors': instructors,
    }
    return render(request, 'core/about.html', context)

def contact(request):
    """Contact page with contact form"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if name and email and subject and message:
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            messages.success(request, 'Your message has been sent successfully!')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    return render(request, 'core/contact.html')

@login_required
def dashboard(request):
    """Student dashboard with enrolled courses and progress"""
    user = request.user
    
    # Get enrolled courses
    enrollments = Enrollment.objects.filter(
        student=user, 
        is_active=True
    ).select_related('course')
    
    # Get course progress
    enrolled_courses = []
    for enrollment in enrollments:
        course = enrollment.course
        total_lessons = course.lessons.count()
        completed_lessons = course.lessons.filter(
            progress__student=user,
            progress__is_completed=True
        ).count()
        
        progress_percentage = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
        
        enrolled_courses.append({
            'course': course,
            'enrollment': enrollment,
            'total_lessons': total_lessons,
            'completed_lessons': completed_lessons,
            'progress_percentage': round(progress_percentage, 1)
        })
    
    context = {
        'enrolled_courses': enrolled_courses,
        'user': user,
    }
    return render(request, 'core/dashboard.html', context)

def pricing(request):
    """Pricing page with course packages"""
    categories = Category.objects.all()
    courses_by_category = {}
    
    for category in categories:
        courses = Course.objects.filter(
            category=category,
            status='published'
        )[:4]
        if courses.exists():
            courses_by_category[category] = courses
    
    context = {
        'categories': categories,
        'courses_by_category': courses_by_category,
    }
    return render(request, 'core/pricing.html', context)

def faq(request):
    """FAQ page with frequently asked questions"""
    faqs = FAQ.objects.filter(is_active=True)
    
    # Group FAQs by category
    faq_categories = {}
    for faq in faqs:
        category = faq.category or 'General'
        if category not in faq_categories:
            faq_categories[category] = []
        faq_categories[category].append(faq)
    
    context = {
        'faq_categories': faq_categories,
    }
    return render(request, 'core/faq.html', context)

def student_projects(request):
    """Student projects showcase page"""
    # This could be expanded to show actual student work
    context = {}
    return render(request, 'core/student_projects.html', context)

def search_courses(request):
    """Search functionality for courses"""
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    difficulty = request.GET.get('difficulty', '')
    
    courses = Course.objects.filter(status='published')
    
    if query:
        courses = courses.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )
    
    if category:
        courses = courses.filter(category__slug=category)
    
    if difficulty:
        courses = courses.filter(difficulty=difficulty)
    
    # Pagination
    paginator = Paginator(courses, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'courses': page_obj,
        'query': query,
        'category': category,
        'difficulty': difficulty,
        'categories': categories,
        'difficulties': Course.DIFFICULTY_CHOICES,
    }
    return render(request, 'core/search.html', context)