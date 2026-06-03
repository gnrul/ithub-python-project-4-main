from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Assignment, Submission


@admin.register(Assignment)
class AssignmentAdmin(ModelAdmin):
    list_display = ['topic', 'weight', 'updated_at']
    list_filter = ['topic__discipline', 'weight']
    search_fields = ['topic__title', 'topic__discipline__title']
    raw_id_fields = ['topic']

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return qs
        if hasattr(request.user, 'teacher'):
            teacher = request.user.teacher

            from courses.models import Course
            courses = Course.objects.filter(teacher=teacher)
            disciplines = courses.values_list('discipline', flat=True).distinct()
            return qs.filter(topic__discipline__in=disciplines)
        return qs.none()


@admin.register(Submission)
class SubmissionAdmin(ModelAdmin):
    list_display = ['student', 'assignment', 'score', 'created_at']
    list_filter = ['assignment__topic__discipline', 'score']
    search_fields = ['student__last_name', 'student__first_name', 'assignment__topic__title']
    raw_id_fields = ['student', 'assignment']

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return qs
        if hasattr(request.user, 'teacher'):
            teacher = request.user.teacher
            from courses.models import Course
            courses = Course.objects.filter(teacher=teacher)
            disciplines = courses.values_list('discipline', flat=True).distinct()
            return qs.filter(assignment__topic__discipline__in=disciplines)
        return qs.none()