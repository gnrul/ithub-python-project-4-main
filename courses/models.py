from django.db import models
from students.models import Group
from staff.models import Teacher

class Discipline(models.Model):
    title = models.CharField(max_length=50, verbose_name="Название")
    duration = models.PositiveIntegerField(verbose_name="Длительность (часы)")
    curriculum = models.FileField(upload_to='curricula/', blank=True, null=True, verbose_name="Учебный план")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at', '-created_at']
        verbose_name = "Дисциплина"
        verbose_name_plural = "Дисциплины"

    def __str__(self):
        return self.title

class Course(models.Model):
    code = models.CharField(max_length=15, verbose_name="Код курса")
    about = models.CharField(max_length=200, blank=True, verbose_name="Описание")
    course_start = models.DateField(blank=True, null=True, verbose_name="Дата начала")
    course_end = models.DateField(blank=True, null=True, verbose_name="Дата окончания")
    discipline = models.ForeignKey(Discipline, on_delete=models.SET_NULL, null=True, verbose_name="Дисциплина")
    group = models.ForeignKey(
        Group, 
        on_delete=models.CASCADE, 
        verbose_name="Группа",
        related_name='courses'          # <-- исправление конфликта
    )
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Преподаватель")

    class Meta:
        ordering = ['code']              # <-- исправлено: теперь по полю code
        indexes = [models.Index(fields=['code']), models.Index(fields=['course_start', 'course_end'])]
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"

    def __str__(self):
        return f"{self.code} - {self.discipline.title if self.discipline else ''}"

class Topic(models.Model):
    ordering_number = models.PositiveIntegerField(verbose_name="Порядковый номер")
    title = models.CharField(max_length=50, verbose_name="Название")
    content = models.TextField(verbose_name="Содержимое")
    duration = models.PositiveIntegerField(verbose_name="Часы")
    discipline = models.ForeignKey(Discipline, on_delete=models.SET_NULL, null=True, verbose_name="Дисциплина")

    class Meta:
        ordering = ['discipline', 'ordering_number']
        unique_together = [['ordering_number', 'discipline']]
        verbose_name = "Учебная тема"
        verbose_name_plural = "Учебные темы"

    def __str__(self):
        return self.title