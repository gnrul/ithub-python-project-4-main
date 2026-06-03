from django.db import models
from django.core.exceptions import ValidationError
from courses.models import Topic
from students.models import Student

class Assignment(models.Model):
    topic = models.OneToOneField(Topic, on_delete=models.SET_NULL, null=True, verbose_name="Тема")
    weight = models.PositiveIntegerField(verbose_name="Максимальный балл")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['topic__discipline', 'topic__ordering_number']
        verbose_name = "Контрольная точка"
        verbose_name_plural = "Контрольные точки"

    def __str__(self):
        return f"КТ по теме {self.topic.title if self.topic else ''}"

class Submission(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="Студент")
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, verbose_name="Контрольная точка")
    answer = models.TextField(verbose_name="Ответ")
    score = models.PositiveIntegerField(null=True, blank=True, default=0, verbose_name="Оценка")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['assignment__topic__discipline', 'assignment__topic__ordering_number']
        verbose_name = "Ответ"
        verbose_name_plural = "Ответы"

    def clean(self):
        if self.score and self.assignment:
            if self.score > self.assignment.weight:
                raise ValidationError("Оценка не может превышать максимальный балл")

    def __str__(self):
        return f"Ответ студента {self.student} на {self.assignment}"