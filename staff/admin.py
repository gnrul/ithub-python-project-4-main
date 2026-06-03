from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Teacher, Manager


@admin.register(Teacher)
class TeacherAdmin(ModelAdmin):
    list_display = ['full_name', 'account']
    search_fields = ['last_name', 'first_name', 'patronymic']

    def full_name(self, obj):
        return f"{obj.last_name} {obj.first_name} {obj.patronymic or ''}".strip()
    full_name.short_description = "ФИО"

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return qs
        return qs.none()


@admin.register(Manager)
class ManagerAdmin(ModelAdmin):
    list_display = ['full_name', 'account']
    search_fields = ['last_name', 'first_name', 'patronymic']

    def full_name(self, obj):
        return f"{obj.last_name} {obj.first_name} {obj.patronymic or ''}".strip()
    full_name.short_description = "ФИО"

    def get_queryset(self, request):
        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return super().get_queryset(request)
        return super().get_queryset(request).none()