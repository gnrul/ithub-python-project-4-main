from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Discipline, Course, Topic


@admin.register(Discipline)
class DisciplineAdmin(ModelAdmin):
    list_display = ['id', 'title', 'duration', 'updated_at']
    list_filter = ['title', 'duration']
    search_fields = ['title']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = [
        'code', 'discipline', 'group', 'teacher', 'course_start', 'course_end'
    ]
    list_filter = [
        'teacher', 'discipline__duration', 'course_start', 'course_end', 'group', 'group__course'
    ]
    search_fields = ['code', 'discipline__title']
    raw_id_fields = ['discipline', 'group', 'teacher']

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return qs
        if hasattr(request.user, 'teacher'):
            teacher = request.user.teacher
            return qs.filter(teacher=teacher)
        return qs.none()


@admin.register(Topic)
class TopicAdmin(ModelAdmin):
    list_display = [
        'ordering_number', 'title', 'discipline', 'duration'
    ]
    list_filter = [
        'discipline', 'duration'
    ]
    search_fields = ['title', 'discipline__title']
    raw_id_fields = ['discipline']

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return qs
        if hasattr(request.user, 'teacher'):
            teacher = request.user.teacher
            
            courses = Course.objects.filter(teacher=teacher)
            disciplines = courses.values_list('discipline', flat=True).distinct()
            return qs.filter(discipline__in=disciplines)
        return qs.none()