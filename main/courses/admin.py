from django.contrib import admin
from .models import Course, Lesson, Enrollment, Progress, CourseReview, Assignment, AssignmentSubmission

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'instructor', 'difficulty', 'status', 'is_featured', 'created_at']
    list_filter = ['status', 'difficulty', 'category', 'is_featured', 'created_at']
    search_fields = ['title', 'description', 'instructor__username']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['status', 'is_featured']
    raw_id_fields = ['instructor', 'category']
    readonly_fields = ['enrolled_students', 'created_at', 'updated_at']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order', 'duration_minutes', 'is_free', 'created_at']
    list_filter = ['course', 'is_free', 'created_at']
    search_fields = ['title', 'course__title']
    list_editable = ['order', 'is_free']
    raw_id_fields = ['course']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrolled_at', 'completed_at', 'is_active']
    list_filter = ['is_active', 'enrolled_at', 'completed_at']
    search_fields = ['student__username', 'course__title']
    raw_id_fields = ['student', 'course']
    readonly_fields = ['enrolled_at']

@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ['student', 'lesson', 'is_completed', 'time_spent_minutes', 'completed_at']
    list_filter = ['is_completed', 'completed_at']
    search_fields = ['student__username', 'lesson__title']
    raw_id_fields = ['student', 'lesson']
    readonly_fields = ['completed_at']

@admin.register(CourseReview)
class CourseReviewAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['student__username', 'course__title', 'comment']
    raw_id_fields = ['student', 'course']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'due_date', 'max_score', 'created_at']
    list_filter = ['course', 'due_date', 'created_at']
    search_fields = ['title', 'course__title']
    raw_id_fields = ['course']
    readonly_fields = ['created_at']

@admin.register(AssignmentSubmission)
class AssignmentSubmissionAdmin(admin.ModelAdmin):
    list_display = ['student', 'assignment', 'submitted_at', 'score']
    list_filter = ['submitted_at', 'score']
    search_fields = ['student__username', 'assignment__title']
    raw_id_fields = ['student', 'assignment']
    readonly_fields = ['submitted_at']
