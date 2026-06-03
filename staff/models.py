from django.db import models
from django.conf import settings

class Teacher(models.Model):
    last_name = models.CharField(max_length=40, verbose_name="Фамилия")
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    patronymic = models.CharField(max_length=40, blank=True, null=True, verbose_name="Отчество")
    account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Аккаунт")

    class Meta:
        ordering = ['last_name', 'first_name', 'patronymic']
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели"

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.patronymic or ''}".strip()

class Manager(models.Model):
    last_name = models.CharField(max_length=40, verbose_name="Фамилия")
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    patronymic = models.CharField(max_length=40, blank=True, null=True, verbose_name="Отчество")
    account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Аккаунт")

    class Meta:
        ordering = ['last_name', 'first_name', 'patronymic']
        verbose_name = "Менеджер"
        verbose_name_plural = "Менеджеры"

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.patronymic or ''}".strip()