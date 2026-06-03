from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Student, Group


@admin.register(Group)
class GroupAdmin(ModelAdmin):
    list_display = ['name', 'course']
    list_filter = ['course']
    search_fields = ['name']
    ordering = ['course', 'name']


@admin.register(Student)
class StudentAdmin(ModelAdmin):
    list_display = ['full_name', 'group', 'account']
    list_filter = ['group']
    search_fields = ['last_name', 'first_name', 'patronymic']

    def full_name(self, obj):
        return f"{obj.last_name} {obj.first_name} {obj.patronymic or ''}".strip()
    full_name.short_description = "ФИО"

    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser or hasattr(request.user, 'manager'):
            return qs
 
        return qs.none()