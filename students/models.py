from django.db import models
from django.conf import settings

class Group(models.Model):
    COURSE_CHOICES = [('1', '1'), ('2', '2'), ('3', '3'), ('4', '4')]  
    name = models.CharField(max_length=15, verbose_name="Название")
    course = models.CharField(max_length=1, choices=COURSE_CHOICES, verbose_name="Курс")
    class Meta:
        ordering = ['course']
        indexes = [models.Index(fields=['course'])]
        verbose_name = "Учебная группа"
        verbose_name_plural = "Учебные группы"

    def __str__(self):
        return self.name

class Student(models.Model):
    last_name = models.CharField(max_length=40, verbose_name="Фамилия")
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    patronymic = models.CharField(max_length=40, blank=True, null=True, verbose_name="Отчество")
    account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Аккаунт")
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Группа")

    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name = "Студент"
        verbose_name_plural = "Студенты"

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.patronymic or ''}".strip()